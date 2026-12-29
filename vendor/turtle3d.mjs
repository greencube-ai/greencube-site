import * as THREE from './three.module.min.js';

/**
 * Interactive 3D GreenCube Turtle celebration stage (Three.js WebGL).
 * - Stays front-facing (no awkward auto-spin) with cute dance bounce, arm waves,
 *   foot taps, eye blinks, and subtle cursor look-at.
 * - Click anywhere to trigger a crisp 3D celebratory backflip + 3D confetti burst.
 * - Drag to peek at the sculpted 3D shell; releases smoothly back to front-facing.
 * - Scales lighting, pedestal rim, and 3D props by tier:
 *     bronze  : 3D ceramic coffee cup + saucer + rising 3D steam puffs
 *     silver  : 3D glossy sunglasses on the turtle + metallic silver stars
 *     gold    : 3D golden crown + warm gold rim light + orbiting 3D gold stars
 *     diamond : 3D golden crown + 4 orbiting faceted 3D diamonds + prismatic rim lights
 */
export function mountTurtle3D(container, level = 'bronze') {
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  container.innerHTML = '';

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.08;
  renderer.domElement.style.display = 'block';
  renderer.domElement.style.width = '100%';
  renderer.domElement.style.height = '100%';
  renderer.domElement.style.cursor = 'pointer';
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 40);
  camera.position.set(0, 1.35, 5.25);
  camera.lookAt(0, 0.18, 0);

  // ---- Tier themes ----
  const TIER = {
    bronze:  { rim: 0xCD7F45, ring: 0xD98B52, light: 0xFFD9B3, confetti: [0xCD7F45, 0xF5D0B0, 0xAFCB7C, 0xFFFDF7] },
    silver:  { rim: 0x94A3B8, ring: 0xCBD5E1, light: 0xDCEBFF, confetti: [0x94A3B8, 0xE2E8F0, 0x8EABE1, 0xFFFDF7] },
    gold:    { rim: 0xF5C531, ring: 0xF9DD5E, light: 0xFFF0A6, confetti: [0xF9DD5E, 0xE6A91A, 0xAFCB7C, 0xFA9F75, 0xFFFDF7] },
    diamond: { rim: 0x60A5FA, ring: 0x7DD3FC, light: 0xBAE6FD, confetti: [0x60A5FA, 0xBAE6FD, 0xF9DD5E, 0xC4B5FD, 0xAFCB7C, 0xFFFFFF] },
  }[level] || { rim: 0xF5C531, ring: 0xF9DD5E, light: 0xFFF0A6, confetti: [0xF9DD5E, 0xAFCB7C] };

  // ---- Studio 3-point lighting ----
  const hemi = new THREE.HemisphereLight(0xFFFDF7, 0xC9D8B4, 1.25);
  scene.add(hemi);

  const keyLight = new THREE.DirectionalLight(0xFFFDF8, 1.65);
  keyLight.position.set(2.8, 5.2, 4.4);
  keyLight.castShadow = true;
  keyLight.shadow.mapSize.set(1024, 1024);
  keyLight.shadow.camera.near = 1;
  keyLight.shadow.camera.far = 14;
  keyLight.shadow.camera.left = -2.6;
  keyLight.shadow.camera.right = 2.6;
  keyLight.shadow.camera.top = 2.6;
  keyLight.shadow.camera.bottom = -2.6;
  keyLight.shadow.bias = -0.0005;
  scene.add(keyLight);

  const rimLight = new THREE.DirectionalLight(TIER.light, level === 'diamond' ? 1.55 : 1.15);
  rimLight.position.set(-3.4, 2.8, -2.6);
  scene.add(rimLight);

  if (level === 'diamond') {
    const prismLight = new THREE.PointLight(0xC084FC, 1.2, 8);
    prismLight.position.set(2.4, 1.8, -1.6);
    scene.add(prismLight);
  }

  // ---- 3D Studio Pedestal ----
  const stageGroup = new THREE.Group();
  stageGroup.position.y = -0.92;
  scene.add(stageGroup);

  const pedestalMat = new THREE.MeshStandardMaterial({ color: 0xFFFDF7, roughness: 0.72, metalness: 0.04 });
  const pedestal = new THREE.Mesh(new THREE.CylinderGeometry(1.48, 1.58, 0.20, 48), pedestalMat);
  pedestal.position.y = -0.10;
  pedestal.receiveShadow = true;
  stageGroup.add(pedestal);

  const ringMat = new THREE.MeshStandardMaterial({
    color: TIER.ring,
    roughness: level === 'gold' || level === 'diamond' ? 0.22 : 0.35,
    metalness: level === 'bronze' ? 0.45 : level === 'silver' ? 0.65 : level === 'gold' ? 0.72 : 0.55,
  });
  const rimRing = new THREE.Mesh(new THREE.TorusGeometry(1.50, 0.042, 16, 64), ringMat);
  rimRing.rotation.x = Math.PI / 2;
  rimRing.position.y = 0.005;
  stageGroup.add(rimRing);

  // ---- Materials for GreenCube's exact mascot ----
  const skinMat = new THREE.MeshStandardMaterial({ color: 0xAFCB7C, roughness: 0.56, metalness: 0.02 });
  const bellyMat = new THREE.MeshStandardMaterial({ color: 0xF4ECD6, roughness: 0.72, metalness: 0.0 });
  const shellRimMat = new THREE.MeshStandardMaterial({ color: 0x5B7642, roughness: 0.42, metalness: 0.06 });
  const shellDomeMat = new THREE.MeshStandardMaterial({ color: 0x769458, roughness: 0.38, metalness: 0.05 });
  const scuteMat = new THREE.MeshStandardMaterial({ color: 0x91AC72, roughness: 0.40, metalness: 0.04 });
  const eyeMat = new THREE.MeshStandardMaterial({ color: 0x161616, roughness: 0.08, metalness: 0.15 });
  const whiteMat = new THREE.MeshBasicMaterial({ color: 0xFFFFFF });
  const cheekMat = new THREE.MeshStandardMaterial({ color: 0xFA9F75, roughness: 0.65, transparent: true, opacity: 0.82 });
  const inkMat = new THREE.MeshStandardMaterial({ color: 0x1A1A1A, roughness: 0.4 });

  // ---- Rigged 3D GreenCube Turtle (sleeker, cuter tummy!) ----
  const turtleRoot = new THREE.Group();
  turtleRoot.position.y = -0.14;
  scene.add(turtleRoot);

  const flipPivot = new THREE.Group();
  turtleRoot.add(flipPivot);

  const bodyGroup = new THREE.Group();
  flipPivot.add(bodyGroup);

  // Slimmer, trim upright torso (smaller tummy!)
  const torso = new THREE.Mesh(new THREE.SphereGeometry(0.56, 36, 32), skinMat);
  torso.scale.set(0.88, 1.06, 0.74);
  torso.position.set(0, -0.10, 0.02);
  torso.castShadow = true;
  torso.receiveShadow = true;
  bodyGroup.add(torso);

  // Slim cute cream belly patch fitted tightly to front chest
  const belly = new THREE.Mesh(new THREE.SphereGeometry(0.46, 32, 28), bellyMat);
  belly.scale.set(0.70, 0.88, 0.36);
  belly.position.set(0, -0.12, 0.29);
  belly.receiveShadow = true;
  bodyGroup.add(belly);

  // Sculpted 3D Shell on back (outer dome + rim + raised hexagonal scute plate)
  const shellGroup = new THREE.Group();
  shellGroup.position.set(0, -0.06, -0.26);
  shellGroup.rotation.x = -0.14;
  bodyGroup.add(shellGroup);

  const shellDome = new THREE.Mesh(new THREE.SphereGeometry(0.60, 32, 28), shellDomeMat);
  shellDome.scale.set(0.92, 1.06, 0.62);
  shellDome.castShadow = true;
  shellDome.receiveShadow = true;
  shellGroup.add(shellDome);

  const shellRim = new THREE.Mesh(new THREE.TorusGeometry(0.53, 0.075, 16, 40), shellRimMat);
  shellRim.scale.set(0.96, 1.10, 0.75);
  shellRim.position.z = 0.08;
  shellRim.castShadow = true;
  shellGroup.add(shellRim);

  // Central hexagonal scute plate on back of shell
  const centerScute = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.28, 0.09, 6), scuteMat);
  centerScute.rotation.x = Math.PI / 2;
  centerScute.position.set(0, 0.02, -0.34);
  shellGroup.add(centerScute);

  // Cute stubby tail at bottom back
  const tail = new THREE.Mesh(new THREE.ConeGeometry(0.11, 0.24, 16), skinMat);
  tail.rotation.x = -Math.PI * 0.65;
  tail.position.set(0, -0.52, -0.44);
  tail.castShadow = true;
  bodyGroup.add(tail);

  // ---- Head group (expressive eyes, blush cheeks, 3D smile, tier headwear) ----
  const headGroup = new THREE.Group();
  headGroup.position.set(0, 0.66, 0.09);
  bodyGroup.add(headGroup);

  const head = new THREE.Mesh(new THREE.SphereGeometry(0.46, 36, 32), skinMat);
  head.scale.set(1.06, 0.96, 0.98);
  head.castShadow = true;
  head.receiveShadow = true;
  headGroup.add(head);

  // Eyes with glossy white catchlights (grouped so they blink cleanly!)
  const eyesGroup = new THREE.Group();
  headGroup.add(eyesGroup);
  for (const side of [-1, 1]) {
    const eyePivot = new THREE.Group();
    eyePivot.position.set(side * 0.17, 0.05, 0.405);
    const eye = new THREE.Mesh(new THREE.SphereGeometry(0.068, 20, 20), eyeMat);
    eye.scale.set(0.95, 1.08, 0.62);
    eyePivot.add(eye);
    const glint = new THREE.Mesh(new THREE.SphereGeometry(0.022, 12, 12), whiteMat);
    glint.position.set(0.022, 0.025, 0.036);
    eyePivot.add(glint);
    eyesGroup.add(eyePivot);
  }

  // Rosy cheeks
  for (const side of [-1, 1]) {
    const cheek = new THREE.Mesh(new THREE.SphereGeometry(0.075, 18, 16), cheekMat);
    cheek.scale.set(1.25, 0.72, 0.42);
    cheek.position.set(side * 0.275, -0.075, 0.345);
    headGroup.add(cheek);
  }

  // Happy 3D curved smile
  const smileCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-0.11, -0.105, 0.42),
    new THREE.Vector3(0, -0.155, 0.445),
    new THREE.Vector3(0.11, -0.105, 0.42),
  ]);
  const smile = new THREE.Mesh(new THREE.TubeGeometry(smileCurve, 18, 0.017, 10, false), inkMat);
  headGroup.add(smile);

  // ---- Arms (hinged at shoulders) ----
  const leftArmPivot = new THREE.Group();
  leftArmPivot.position.set(-0.46, 0.12, 0.07);
  bodyGroup.add(leftArmPivot);
  const leftArm = new THREE.Mesh(new THREE.CapsuleGeometry(0.115, 0.24, 12, 18), skinMat);
  leftArm.position.set(-0.10, -0.08, 0.04);
  leftArm.rotation.z = 0.55;
  leftArm.castShadow = true;
  leftArmPivot.add(leftArm);

  const rightArmPivot = new THREE.Group();
  rightArmPivot.position.set(0.46, 0.12, 0.07);
  bodyGroup.add(rightArmPivot);
  const rightArm = new THREE.Mesh(new THREE.CapsuleGeometry(0.115, 0.24, 12, 18), skinMat);
  rightArm.position.set(0.10, -0.08, 0.04);
  rightArm.rotation.z = -0.55;
  rightArm.castShadow = true;
  rightArmPivot.add(rightArm);

  // ---- Feet (hinged at hips) ----
  const leftLegPivot = new THREE.Group();
  leftLegPivot.position.set(-0.24, -0.56, 0.06);
  bodyGroup.add(leftLegPivot);
  const leftFoot = new THREE.Mesh(new THREE.SphereGeometry(0.19, 24, 20), skinMat);
  leftFoot.scale.set(1.05, 0.72, 1.28);
  leftFoot.position.set(0, -0.08, 0.06);
  leftFoot.castShadow = true;
  leftLegPivot.add(leftFoot);

  const rightLegPivot = new THREE.Group();
  rightLegPivot.position.set(0.24, -0.56, 0.06);
  bodyGroup.add(rightLegPivot);
  const rightFoot = new THREE.Mesh(new THREE.SphereGeometry(0.19, 24, 20), skinMat);
  rightFoot.scale.set(1.05, 0.72, 1.28);
  rightFoot.position.set(0, -0.08, 0.06);
  rightFoot.castShadow = true;
  rightLegPivot.add(rightFoot);

  // =========================================================================
  // TIER-SPECIFIC 3D PROPS (different depending on how much they supported!)
  // =========================================================================
  const steamPuffs = [];
  const orbiters = [];

  if (level === 'bronze') {
    // 3D ceramic espresso cup + saucer + rising steam puffs beside the turtle
    const cupGroup = new THREE.Group();
    cupGroup.position.set(0.92, 0.01, 0.42);
    stageGroup.add(cupGroup);

    const ceramicMat = new THREE.MeshStandardMaterial({ color: 0xFFFDF7, roughness: 0.25, metalness: 0.05 });
    const saucer = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.24, 0.04, 32), ceramicMat);
    saucer.position.y = 0.02;
    saucer.castShadow = true;
    saucer.receiveShadow = true;
    cupGroup.add(saucer);

    const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.17, 0.30, 32), ceramicMat);
    cup.position.y = 0.19;
    cup.castShadow = true;
    cupGroup.add(cup);

    const coffeeTop = new THREE.Mesh(
      new THREE.CylinderGeometry(0.195, 0.195, 0.02, 28),
      new THREE.MeshStandardMaterial({ color: 0x5C3317, roughness: 0.15, metalness: 0.1 })
    );
    coffeeTop.position.y = 0.335;
    cupGroup.add(coffeeTop);

    const handle = new THREE.Mesh(new THREE.TorusGeometry(0.095, 0.026, 12, 24, Math.PI * 1.15), ceramicMat);
    handle.position.set(0.21, 0.20, 0);
    handle.rotation.z = -Math.PI * 0.55;
    cupGroup.add(handle);

    const steamMat = new THREE.MeshStandardMaterial({ color: 0xFFFFFF, roughness: 0.9, transparent: true, opacity: 0.65 });
    for (let i = 0; i < 4; i++) {
      const puff = new THREE.Mesh(new THREE.SphereGeometry(0.055, 14, 14), steamMat.clone());
      puff.userData = { phase: i * 1.55, baseX: (i % 2 === 0 ? -0.04 : 0.04) };
      cupGroup.add(puff);
      steamPuffs.push(puff);
    }
  }

  if (level === 'silver') {
    // 3D glossy cool shades on the turtle's face + metallic silver stars
    const shades = new THREE.Group();
    shades.position.set(0, 0.055, 0.435);
    headGroup.add(shades);

    const frameMat = new THREE.MeshStandardMaterial({ color: 0x1A1A1A, roughness: 0.18, metalness: 0.45 });
    const lensMat = new THREE.MeshStandardMaterial({ color: 0x0F172A, roughness: 0.06, metalness: 0.85 });
    const chromeMat = new THREE.MeshStandardMaterial({ color: 0xE2E8F0, roughness: 0.16, metalness: 0.9 });

    for (const side of [-1, 1]) {
      const lens = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.135, 0.035), lensMat);
      lens.position.set(side * 0.165, 0, 0);
      shades.add(lens);
      const bar = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.025, 0.042), frameMat);
      bar.position.set(side * 0.165, 0.068, 0);
      shades.add(bar);
    }
    const bridge = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.024, 0.04), chromeMat);
    bridge.position.set(0, 0.03, 0);
    shades.add(bridge);

    const starMat = new THREE.MeshStandardMaterial({ color: 0xE2E8F0, roughness: 0.16, metalness: 0.92 });
    for (let i = 0; i < 4; i++) {
      const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.11, 0), starMat);
      star.userData = { angle: (i / 4) * Math.PI * 2, radius: 1.25, yBase: 0.42 + (i % 2) * 0.35, speed: 0.85 };
      scene.add(star);
      orbiters.push(star);
    }
  }

  if (level === 'gold' || level === 'diamond') {
    // Sculpted 3D metallic Golden Crown on top of the turtle's head!
    const crown = new THREE.Group();
    crown.position.set(0, 0.43, 0.02);
    crown.rotation.z = -0.06;
    headGroup.add(crown);

    const goldMat = new THREE.MeshStandardMaterial({ color: 0xF5C531, roughness: 0.22, metalness: 0.82 });
    const pearlMat = new THREE.MeshStandardMaterial({ color: 0xFFF7C2, roughness: 0.18, metalness: 0.4 });
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.23, 0.21, 0.11, 24), goldMat);
    band.castShadow = true;
    crown.add(band);

    const spikes = 5;
    for (let i = 0; i < spikes; i++) {
      const a = (i / spikes) * Math.PI * 2;
      const spike = new THREE.Mesh(new THREE.ConeGeometry(0.065, 0.20, 12), goldMat);
      spike.position.set(Math.cos(a) * 0.185, 0.14, Math.sin(a) * 0.185);
      spike.rotation.z = -Math.cos(a) * 0.18;
      spike.rotation.x = Math.sin(a) * 0.18;
      spike.castShadow = true;
      crown.add(spike);

      const pearl = new THREE.Mesh(new THREE.SphereGeometry(0.032, 12, 12), pearlMat);
      pearl.position.set(Math.cos(a) * 0.205, 0.25, Math.sin(a) * 0.205);
      crown.add(pearl);
    }

    // Front jewel on the crown
    const jewelMat = new THREE.MeshPhysicalMaterial({
      color: level === 'diamond' ? 0x38BDF8 : 0xEF4444,
      roughness: 0.05,
      metalness: 0.15,
      clearcoat: 1.0,
    });
    const jewel = new THREE.Mesh(new THREE.OctahedronGeometry(0.052, 0), jewelMat);
    jewel.position.set(0, 0.02, 0.225);
    crown.add(jewel);
  }

  if (level === 'gold') {
    const goldStarMat = new THREE.MeshStandardMaterial({ color: 0xF9DD5E, roughness: 0.20, metalness: 0.82 });
    for (let i = 0; i < 5; i++) {
      const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.115, 0), goldStarMat);
      gem.scale.set(1, 1.35, 1);
      gem.userData = { angle: (i / 5) * Math.PI * 2, radius: 1.32, yBase: 0.35 + (i % 2) * 0.42, speed: 0.95 };
      scene.add(gem);
      orbiters.push(gem);
    }
  }

  if (level === 'diamond') {
    const diaMat = new THREE.MeshPhysicalMaterial({
      color: 0x7DD3FC,
      emissive: 0x1D4ED8,
      emissiveIntensity: 0.18,
      roughness: 0.05,
      metalness: 0.22,
      clearcoat: 1.0,
      clearcoatRoughness: 0.04,
      flatShading: true,
    });
    for (let i = 0; i < 6; i++) {
      const gem = new THREE.Mesh(new THREE.OctahedronGeometry(0.15, 0), diaMat);
      gem.scale.set(0.95, 1.35, 0.95);
      gem.userData = { angle: (i / 6) * Math.PI * 2, radius: 1.38, yBase: 0.28 + (i % 3) * 0.34, speed: 1.05 };
      scene.add(gem);
      orbiters.push(gem);
    }
  }

  // ---- Real 3D Tumbling Confetti Pool ----
  const confettiGroup = new THREE.Group();
  scene.add(confettiGroup);
  const confettiGeo = new THREE.PlaneGeometry(0.11, 0.06);
  const confettiList = [];
  const confettiCount = { bronze: 24, silver: 36, gold: 56, diamond: 78 }[level] || 40;

  function burstConfetti() {
    for (let i = 0; i < confettiCount; i++) {
      let mesh = confettiList[i];
      if (!mesh) {
        const mat = new THREE.MeshStandardMaterial({
          color: TIER.confetti[i % TIER.confetti.length],
          roughness: 0.35,
          metalness: 0.25,
          side: THREE.DoubleSide,
        });
        mesh = new THREE.Mesh(confettiGeo, mat);
        confettiGroup.add(mesh);
        confettiList.push(mesh);
      }
      const a = Math.random() * Math.PI * 2;
      const spd = 0.025 + Math.random() * 0.055;
      mesh.position.set((Math.random() - 0.5) * 0.4, 0.25 + Math.random() * 0.3, (Math.random() - 0.5) * 0.4);
      mesh.userData = {
        vx: Math.cos(a) * spd,
        vy: 0.055 + Math.random() * 0.075,
        vz: Math.sin(a) * spd,
        rx: (Math.random() - 0.5) * 0.22,
        ry: (Math.random() - 0.5) * 0.22,
        life: 1.0,
      };
      mesh.visible = true;
    }
  }
  if (!reduced) burstConfetti();

  // ---- Interaction: mouse look-at, gentle spring drag, click to 3D backflip! ----
  let pointerX = 0, pointerY = 0;
  let dragging = false, dragMoved = false, lastX = 0;
  let userYaw = 0; // springs smoothly back to 0 so turtle stays front-facing!
  let flipT = 0;   // 1 -> 0 backflip progress

  const onPointerMove = (e) => {
    const rect = renderer.domElement.getBoundingClientRect();
    pointerX = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    pointerY = ((e.clientY - rect.top) / rect.height) * 2 - 1;
    if (dragging) {
      const dx = e.clientX - lastX;
      lastX = e.clientX;
      if (Math.abs(dx) > 3) dragMoved = true;
      userYaw = Math.max(-1.4, Math.min(1.4, userYaw + dx * 0.012));
    }
  };
  const onPointerDown = (e) => {
    dragging = true;
    dragMoved = false;
    lastX = e.clientX;
    renderer.domElement.setPointerCapture?.(e.pointerId);
  };
  const onPointerUp = () => {
    if (dragging && !dragMoved) {
      flipT = 1.0;
      if (!reduced) burstConfetti();
    }
    dragging = false;
  };
  const onPointerLeave = () => {
    pointerX = 0;
    pointerY = 0;
  };

  renderer.domElement.addEventListener('pointerdown', onPointerDown);
  renderer.domElement.addEventListener('pointerleave', onPointerLeave);
  window.addEventListener('pointermove', onPointerMove);
  window.addEventListener('pointerup', onPointerUp);

  const resize = () => {
    const r = container.getBoundingClientRect();
    const w = Math.max(1, r.width);
    const h = Math.max(1, r.height);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h, false);
  };
  resize();
  window.addEventListener('resize', resize);

  // ---- Main 60fps animation loop ----
  let rafId = 0;
  const start = performance.now();

  function animate(now) {
    const t = (now - start) / 1000;
    const speed = level === 'gold' || level === 'diamond' ? 5.2 : 4.2;
    const beat = reduced ? 0 : t * speed;

    // Smoothly spring back to front-facing when not dragging (NO awkward auto-spin!)
    if (!dragging) {
      userYaw *= 0.90;
    }

    // 3D Backflip jump impulse
    let flipRotX = 0;
    let flipJumpY = 0;
    if (flipT > 0) {
      flipT = Math.max(0, flipT - 0.025);
      const p = 1 - flipT;
      // Ease in-out full 360° backflip
      const eased = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
      flipRotX = -eased * Math.PI * 2;
      flipJumpY = Math.sin(p * Math.PI) * 0.92;
    }

    // Musical bounce + subtle squash & stretch
    const hop = reduced ? 0 : Math.abs(Math.sin(beat)) * (level === 'diamond' ? 0.24 : 0.18);
    const stretch = reduced ? 0 : Math.sin(beat * 2) * 0.045;
    turtleRoot.position.y = -0.14 + hop + flipJumpY;
    turtleRoot.scale.set(1 - stretch * 0.65, 1 + stretch, 1 - stretch * 0.65);

    // Front-facing charm (~3/4 tiny groove sway, never turns away!)
    const baseYaw = -0.14 + (reduced ? 0 : Math.sin(beat * 0.5) * 0.14);
    turtleRoot.rotation.y = baseYaw + userYaw;
    flipPivot.rotation.x = flipRotX;
    bodyGroup.rotation.z = reduced ? 0 : Math.sin(beat) * 0.10;

    // Head looks gently toward cursor + happy tilt
    const targetHeadY = Math.max(-0.42, Math.min(0.42, pointerX * 0.36));
    const targetHeadX = Math.max(-0.22, Math.min(0.24, pointerY * 0.20));
    headGroup.rotation.y += (targetHeadY - headGroup.rotation.y) * 0.12;
    headGroup.rotation.x += (targetHeadX - headGroup.rotation.x) * 0.12;
    headGroup.rotation.z = reduced ? 0 : -Math.sin(beat) * 0.08;

    // Periodic cute blink
    const blink = !reduced && (t % 4.3) > 4.14;
    eyesGroup.children.forEach((ep) => {
      ep.scale.y = blink ? 0.12 : 1;
    });

    // Joyful 3D arm waves & foot taps
    leftArmPivot.rotation.z = reduced ? 0.2 : 0.35 + Math.sin(beat * 2) * 0.52;
    leftArmPivot.rotation.x = reduced ? 0 : Math.cos(beat) * 0.24;
    rightArmPivot.rotation.z = reduced ? -0.2 : -0.35 + Math.sin(beat * 2) * 0.52;
    rightArmPivot.rotation.x = reduced ? 0 : -Math.cos(beat) * 0.24;

    leftLegPivot.rotation.x = reduced ? 0 : Math.max(0, Math.sin(beat * 2)) * -0.45;
    rightLegPivot.rotation.x = reduced ? 0 : Math.max(0, -Math.sin(beat * 2)) * -0.45;
    tail.rotation.z = reduced ? 0 : Math.sin(beat * 3) * 0.35;

    // Steam puffs for Bronze coffee cup
    steamPuffs.forEach((puff) => {
      const cycle = ((t * 0.65 + puff.userData.phase) % 2.0) / 2.0;
      puff.position.set(
        puff.userData.baseX + Math.sin(t * 2.5 + puff.userData.phase) * 0.04,
        0.38 + cycle * 0.52,
        0
      );
      const s = 0.6 + cycle * 0.85;
      puff.scale.setScalar(s);
      puff.material.opacity = Math.sin(cycle * Math.PI) * 0.55;
    });

    // Orbiting 3D stars / faceted diamonds
    orbiters.forEach((o, i) => {
      const a = o.userData.angle + (reduced ? 0 : t * o.userData.speed);
      o.position.set(
        Math.cos(a) * o.userData.radius,
        o.userData.yBase + (reduced ? 0 : Math.sin(t * 2.4 + i) * 0.14),
        Math.sin(a) * o.userData.radius
      );
      if (!reduced) {
        o.rotation.y = t * 1.8 + i;
        o.rotation.x = Math.sin(t * 1.4 + i) * 0.4;
      }
    });

    // Update 3D confetti
    confettiList.forEach((c) => {
      if (!c.visible) return;
      const u = c.userData;
      c.position.x += u.vx;
      c.position.y += u.vy;
      c.position.z += u.vz;
      u.vy -= 0.0022;
      u.vx *= 0.99;
      u.vz *= 0.99;
      c.rotation.x += u.rx;
      c.rotation.y += u.ry;
      u.life -= 0.0065;
      if (u.life <= 0 || c.position.y < -1.1) c.visible = false;
    });

    renderer.render(scene, camera);
    rafId = requestAnimationFrame(animate);
  }
  rafId = requestAnimationFrame(animate);

  return () => {
    cancelAnimationFrame(rafId);
    window.removeEventListener('resize', resize);
    window.removeEventListener('pointermove', onPointerMove);
    window.removeEventListener('pointerup', onPointerUp);
    renderer.domElement.removeEventListener('pointerdown', onPointerDown);
    renderer.domElement.removeEventListener('pointerleave', onPointerLeave);
    renderer.dispose();
    container.innerHTML = '';
  };
}
