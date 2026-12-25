"""Open a page in headless Edge and return its HTML after its scripts ran.

Edge's --dump-dom stopped working with Edge 159 on Windows: msedge.exe now hands the page to a browser it starts in the
background and returns at once, so nothing reaches our stdout. This asks Edge itself over its debugging port instead,
with the standard library only (a small WebSocket client), and closes Edge when done.

    html = edge_dom.dom(EDGE, 'file:///C:/.../p.html', profile_folder)
"""
import base64, json, os, socket, struct, subprocess, time, urllib.request


def _connect(ws_url):
    host, path = ws_url.split('//', 1)[1].split('/', 1); name, port = host.split(':')
    s = socket.create_connection((name, int(port)), timeout=60)
    key = base64.b64encode(os.urandom(16)).decode()
    s.sendall(f'GET /{path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
              f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
    buf = b''
    while b'\r\n\r\n' not in buf:
        chunk = s.recv(4096); assert chunk, 'Edge closed the connection'; buf += chunk
    assert b' 101 ' in buf.split(b'\r\n', 1)[0], buf[:200]
    return _Socket(s, buf.split(b'\r\n\r\n', 1)[1])


class _Socket:
    def __init__(self, s, left): self.s, self.left, self.n = s, left, 0

    def _take(self, k):
        while len(self.left) < k:
            chunk = self.s.recv(1 << 16); assert chunk, 'Edge closed the connection'; self.left += chunk
        out, self.left = self.left[:k], self.left[k:]
        return out

    def _send(self, obj):
        data = json.dumps(obj).encode(); mask = os.urandom(4); n = len(data)
        size = bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack('>H', n) if n < 65536 else bytes([0x80 | 127]) + struct.pack('>Q', n)
        self.s.sendall(bytes([0x81]) + size + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def _recv(self):
        msg = b''
        while True:
            b0, b1 = self._take(2); n = b1 & 0x7f
            if n == 126: n = struct.unpack('>H', self._take(2))[0]
            elif n == 127: n = struct.unpack('>Q', self._take(8))[0]
            msg += self._take(n)
            if b0 & 0x80: return json.loads(msg)

    def call(self, method, **params):
        self.n += 1; self._send({'id': self.n, 'method': method, 'params': params})
        while True:
            r = self._recv()
            if r.get('id') == self.n:
                assert 'error' not in r, r
                return r['result']

    def js(self, expr): return self.call('Runtime.evaluate', expression=expr, returnByValue=True)['result'].get('value')

    def close(self): self.s.close()


def dom(edge, url, profile, size='1280,900', timeout=60):
    """The page's HTML once it has loaded and stopped changing (the scripts finished drawing)"""
    proc = subprocess.Popen([edge, '--headless=new', '--disable-gpu', '--disable-extensions', '--no-first-run',
                             f'--user-data-dir={profile}', f'--window-size={size}', '--remote-debugging-port=0', 'about:blank'])
    port_file, start = os.path.join(profile, 'DevToolsActivePort'), time.time()
    def port():  # the browser may still be writing it: then it is not there yet
        try: return open(port_file).read().strip()
        except OSError: return ''
    while not port():
        assert time.time() - start < timeout, 'Edge did not open its debugging port'; time.sleep(0.1)
    port = open(port_file).read().split()[0]
    tab = next(t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list')) if t['type'] == 'page')
    page = _connect(tab['webSocketDebuggerUrl'])
    try:
        page.call('Page.enable'); page.call('Page.navigate', url=url); start = time.time()
        while page.js('document.readyState') != 'complete':
            assert time.time() - start < timeout, 'the page did not finish loading'; time.sleep(0.1)
        last, same = None, 0
        while same < 3:                         # unchanged for three looks in a row, 0.3 s apart
            assert time.time() - start < timeout, 'the page kept changing'
            time.sleep(0.3); now = page.js('document.documentElement.outerHTML')
            same = same + 1 if now == last else 0; last = now
        return last
    finally:
        page.close()
        try:
            browser = _connect(json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/version'))['webSocketDebuggerUrl'])
            browser._send({'id': 1, 'method': 'Browser.close'}); browser.close()
        except OSError:
            pass
        try: proc.wait(timeout=10)
        except subprocess.TimeoutExpired: proc.kill(); proc.wait()   # the page is already read; a busy laptop closes Edge slowly
