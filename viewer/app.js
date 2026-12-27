import * as THREE from "./vendor/three.module.min.js";

const REPO_BASE = "https://github.com/Colorado-Startups/fusion-reactor/blob/main/02_challenges/";

const PALETTE = {
  navy: 0x001970,
  navyMid: 0x243b8c,
  mist: 0xfef0e9,
  ground: 0xf6f7fb,
  alpenglowGlow: 0xff9b5a,
  alpenglowMark: 0xd26600,
  alpenglowInk: 0x9a4901,
  gold: 0xf2b233,
  violet: 0x7b5cff,
  iceSteel: 0xcbd7ef,
  gridLine: 0xd7dfee,
};

const DESIGN_META = {
  open_lab_micro: {
    label: "Open Lab / Micro · Clock 1 bench (0 MWe) / Clock 3 (1-10 MWe)",
    clock: "Clock 1 / Clock 3",
    chambers: 1,
    camRadius: 6.4,
    camElev: 0.42,
    camAzim: 0.72,
    coolerBays: 0,
    padSize: [4.2, 0.24, 3.0],
  },
  modular_block: {
    label: "Modular Block · 50 MWe core, stackable 2-4x to 200 MWe (N+1)",
    clock: "Clock 2 / Clock 3",
    chambers: 2,
    camRadius: 9.2,
    camElev: 0.36,
    camAzim: 0.78,
    coolerBays: 4,
    padSize: [7.8, 0.34, 4.4],
  },
  utility_plant: {
    label: "Utility Plant · 400-500 MWe brownfield / Star Campus class",
    clock: "Clock 2 MOU / Clock 3",
    chambers: 4,
    camRadius: 13.0,
    camElev: 0.34,
    camAzim: 0.68,
    coolerBays: 8,
    padSize: [12.4, 0.42, 5.8],
  },
};

const SUBSYSTEMS = [
  {
    id: "driver",
    name: "Laser / Driver Array",
    tag: "CH-01 / CH-06",
    colorHex: "#7B5CFF",
    clock: "Clock 1/2/3",
    body: "High-repetition KrF or DPSSL laser beamlines (Flagship Pathway A) inspired by CSU ATLAS and Xcimer Phoenix, or plug-in HTS/MgB2 coils for magnetic and FRC cores.",
    goal: "1-10 Hz, >= 10% eff.",
    file: "CH-01_high_rep_driver_and_optics.md",
  },
  {
    id: "core",
    name: "Reaction Chamber & Core",
    tag: "CH-02 / CH-09",
    colorHex: "#FF9B5A",
    clock: "Clock 1 (lab) -> Clock 3",
    body: "No laser fusion machine puts electricity on a grid today. Swap above between Laser IFE (spherical target cavity), HTS Magnetic (torus), and Pulsed FRC (linear).",
    goal: "Net Q_e > 1 (Clock 3)",
    file: "CH-09_open_lab_bench_to_micro_unit.md",
  },
  {
    id: "blanket",
    name: "FLiBe Breeding Blanket",
    tag: "CH-03 / CH-05",
    colorHex: "#D26600",
    clock: "Clock 2 / Clock 3",
    body: "Flowing molten FLiBe (Li2BeF4) or ceramic lithium breeder captures 14.1 MeV D-T neutrons, breeds self-sufficient tritium, and shields structural steel walls.",
    goal: "TBR >= 1.15, ~0.8-1.2 m",
    file: "CH-03_liquid_wall_and_tritium_breeding.md",
  },
  {
    id: "cooling",
    name: "Dry-Cooled sCO2 Brayton",
    tag: "CH-04",
    colorHex: "#F2B233",
    clock: "Clock 2 / Clock 3",
    body: "Compact closed-loop supercritical CO2 recompression cycle paired with air-fin dry coolers built for Northern Colorado's semi-arid plains with near-zero water use.",
    goal: ">= 42% eff., ~0 water",
    file: "CH-04_dry_cooled_sco2_and_dec.md",
  },
  {
    id: "safety",
    name: "Part 30 Shielding & Safety",
    tag: "CH-07 / CH-08",
    colorHex: "#001970",
    clock: "Clock 2",
    body: "Zero runaway chain reaction: passive shutdown on power loss, N+1 cassette bays, low-activation RAFM/SiC waste, and open NRC proposed 10 CFR Part 30 dossier.",
    goal: "LLRW only, >= 92% avail.",
    file: "CH-08_inherent_safety_and_part30_licensing.md",
  },
];

const canvas = document.getElementById("scene-canvas");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.outputColorSpace = THREE.SRGBColorSpace;

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.ground);

const camera = new THREE.PerspectiveCamera(38, 16 / 9, 0.1, 120);

// Sunlit Colorado lighting (zero pure black shadows).
scene.add(new THREE.HemisphereLight(0xffffff, 0xd8d1e8, 1.4));
const keyLight = new THREE.DirectionalLight(0xfff7f0, 1.45);
keyLight.position.set(10, 14, 11);
scene.add(keyLight);
const rimLight = new THREE.DirectionalLight(0xc2d4ff, 0.85);
rimLight.position.set(-9, 7, -10);
scene.add(rimLight);

const grid = new THREE.GridHelper(24, 24, 0xb8c5e2, PALETTE.gridLine);
grid.position.y = -0.02;
scene.add(grid);

const rootGroup = new THREE.Group();
scene.add(rootGroup);

let activeDesign = "open_lab_micro";
let activePathway = "laser_ife";
let selectedSubsystem = null;
let explodeFactor = 0.14;
let pulsesOn = true;

let camRadius = DESIGN_META.open_lab_micro.camRadius;
let camElev = DESIGN_META.open_lab_micro.camElev;
let camAzim = DESIGN_META.open_lab_micro.camAzim;
let targetRadius = camRadius;
let targetElev = camElev;
let targetAzim = camAzim;

const explodeNodes = [];
const pulseMeshes = [];
const subsystemMeshes = new Map();

function registerMesh(mesh, subsystemId) {
  mesh.userData.subsystemId = subsystemId;
  if (!subsystemMeshes.has(subsystemId)) subsystemMeshes.set(subsystemId, []);
  subsystemMeshes.get(subsystemId).push(mesh);
  return mesh;
}

function registerExplode(obj, dx, dy, dz) {
  obj.userData.basePos = obj.position.clone();
  obj.userData.explodeVec = new THREE.Vector3(dx, dy, dz);
  explodeNodes.push(obj);
}

function clearGroup(group) {
  explodeNodes.length = 0;
  pulseMeshes.length = 0;
  subsystemMeshes.clear();
  const materials = new Set();
  group.traverse((obj) => {
    if (obj.geometry) obj.geometry.dispose();
    if (obj.material) {
      const list = Array.isArray(obj.material) ? obj.material : [obj.material];
      for (const m of list) materials.add(m);
    }
  });
  for (const m of materials) m.dispose();
  group.clear();
}

function makeMat(hex, opts = {}) {
  return new THREE.MeshStandardMaterial({
    color: hex,
    roughness: opts.roughness ?? 0.36,
    metalness: opts.metalness ?? 0.25,
    transparent: opts.transparent ?? false,
    opacity: opts.opacity ?? 1.0,
    emissive: opts.emissive ?? PALETTE.navy,
    emissiveIntensity: opts.emissiveIntensity ?? 0.0,
  });
}

function buildChamber(xOffset, yBase, scale) {
  const unit = new THREE.Group();
  unit.position.set(xOffset, yBase, 0);

  // FLiBe semi-transparent breeding blanket shell.
  const blanketMat = makeMat(PALETTE.alpenglowMark, {
    roughness: 0.28,
    metalness: 0.18,
    transparent: true,
    opacity: 0.36,
  });

  // Glowing core plasma mesh (always visible inside blanket).
  const coreMat = makeMat(PALETTE.alpenglowGlow, {
    emissive: PALETTE.alpenglowGlow,
    emissiveIntensity: 0.95,
    roughness: 0.18,
  });

  const driverMat = makeMat(PALETTE.violet, {
    emissive: PALETTE.violet,
    emissiveIntensity: 0.55,
    roughness: 0.22,
  });

  const shieldMat = makeMat(PALETTE.navyMid, { roughness: 0.42, metalness: 0.55 });

  if (activePathway === "laser_ife") {
    const blanket = new THREE.Mesh(new THREE.SphereGeometry(0.95 * scale, 28, 22), blanketMat);
    unit.add(registerMesh(blanket, "blanket"));
    registerExplode(blanket, 0, 0.7 * scale, 0);

    const core = new THREE.Mesh(new THREE.SphereGeometry(0.42 * scale, 24, 18), coreMat);
    unit.add(registerMesh(core, "core"));
    pulseMeshes.push(core);

    // 4 converging laser beamlines (Flagship Pathway A).
    const angles = [0.6, 2.54, 3.74, 5.68];
    for (const ang of angles) {
      const beam = new THREE.Mesh(new THREE.CylinderGeometry(0.06 * scale, 0.09 * scale, 1.45 * scale, 12), driverMat);
      beam.position.set(Math.cos(ang) * 1.18 * scale, 0.25 * scale, Math.sin(ang) * 1.18 * scale);
      beam.rotation.z = Math.PI / 2;
      beam.rotation.y = -ang;
      unit.add(registerMesh(beam, "driver"));
      registerExplode(beam, Math.cos(ang) * 0.75 * scale, 0.15 * scale, Math.sin(ang) * 0.75 * scale);
      pulseMeshes.push(beam);
    }
  } else if (activePathway === "hts_magnetic") {
    const torusBlanket = new THREE.Mesh(new THREE.TorusGeometry(0.88 * scale, 0.34 * scale, 16, 40), blanketMat);
    torusBlanket.rotation.x = Math.PI / 2;
    unit.add(registerMesh(torusBlanket, "blanket"));
    registerExplode(torusBlanket, 0, 0.75 * scale, 0);

    const plasma = new THREE.Mesh(new THREE.TorusGeometry(0.88 * scale, 0.16 * scale, 14, 40), coreMat);
    plasma.rotation.x = Math.PI / 2;
    unit.add(registerMesh(plasma, "core"));
    pulseMeshes.push(plasma);

    // 6 demountable REBCO / MgB2 D-coils.
    for (let i = 0; i < 6; i++) {
      const ang = (i / 6) * Math.PI * 2;
      const coil = new THREE.Mesh(new THREE.TorusGeometry(0.42 * scale, 0.055 * scale, 10, 22), driverMat);
      coil.position.set(Math.cos(ang) * 0.88 * scale, 0, Math.sin(ang) * 0.88 * scale);
      coil.rotation.y = -ang;
      unit.add(registerMesh(coil, "driver"));
      registerExplode(coil, Math.cos(ang) * 0.55 * scale, 0.2 * scale, Math.sin(ang) * 0.55 * scale);
    }
  } else {
    // Pulsed FRC / Z-pinch linear chamber.
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(0.56 * scale, 0.56 * scale, 1.95 * scale, 24), blanketMat);
    cyl.rotation.z = Math.PI / 2;
    unit.add(registerMesh(cyl, "blanket"));
    registerExplode(cyl, 0, 0.7 * scale, 0);

    const arc = new THREE.Mesh(new THREE.CylinderGeometry(0.22 * scale, 0.22 * scale, 1.75 * scale, 20), coreMat);
    arc.rotation.z = Math.PI / 2;
    unit.add(registerMesh(arc, "core"));
    pulseMeshes.push(arc);

    for (const sx of [-0.75, -0.25, 0.25, 0.75]) {
      const ring = new THREE.Mesh(new THREE.TorusGeometry(0.68 * scale, 0.055 * scale, 10, 24), driverMat);
      ring.position.set(sx * scale, 0, 0);
      ring.rotation.y = Math.PI / 2;
      unit.add(registerMesh(ring, "driver"));
      registerExplode(ring, sx * 0.35 * scale, 0.1 * scale, 0);
    }
  }

  // Lower shield pedestal.
  const ped = new THREE.Mesh(new THREE.CylinderGeometry(0.76 * scale, 0.92 * scale, 0.35 * scale, 20), shieldMat);
  ped.position.y = -0.95 * scale;
  unit.add(registerMesh(ped, "safety"));
  registerExplode(ped, 0, -0.4 * scale, 0);

  return unit;
}

function buildScene() {
  clearGroup(rootGroup);
  const meta = DESIGN_META[activeDesign];
  const [pw, ph, pd] = meta.padSize;

  // Base structural pad (NRC Part 30 shielded containment plinth).
  const padMat = makeMat(PALETTE.navy, { roughness: 0.38, metalness: 0.6 });
  const pad = new THREE.Mesh(new THREE.BoxGeometry(pw, ph, pd), padMat);
  pad.position.set(0, ph / 2, 0);
  rootGroup.add(registerMesh(pad, "safety"));

  // Dry-cooled sCO2 air-fin heat exchanger bays along the rear edge.
  if (meta.coolerBays > 0) {
    const finMat = makeMat(PALETTE.gold, { roughness: 0.32, metalness: 0.45 });
    const bayW = (pw * 0.86) / meta.coolerBays;
    for (let i = 0; i < meta.coolerBays; i++) {
      const bx = -pw * 0.43 + bayW * (i + 0.5);
      const bay = new THREE.Mesh(new THREE.BoxGeometry(bayW * 0.78, 1.05, 0.9), finMat);
      bay.position.set(bx, ph + 0.525, -pd / 2 + 0.55);
      rootGroup.add(registerMesh(bay, "cooling"));
      registerExplode(bay, 0, 0.25, -0.95);
    }
  }

  // Reactor chambers.
  const n = meta.chambers;
  const chamberScale = activeDesign === "open_lab_micro" ? 0.95 : activeDesign === "modular_block" ? 1.0 : 0.88;
  const span = n === 1 ? 0 : pw * 0.68;
  const yCenter = ph + 1.32 * chamberScale;
  for (let i = 0; i < n; i++) {
    const x = n === 1 ? 0 : -span / 2 + (i * span) / (n - 1);
    const zShift = meta.coolerBays > 0 ? 0.38 : 0;
    const ch = buildChamber(x, yCenter, chamberScale);
    ch.position.z = zShift;
    rootGroup.add(ch);
  }

  // Shared optical/grid bus rail for multi-chamber N+1 Modular Block and Utility Plant.
  if (n > 1) {
    const busMat = makeMat(PALETTE.iceSteel, { roughness: 0.3, metalness: 0.65 });
    const rail = new THREE.Mesh(new THREE.BoxGeometry(span + 1.2, 0.14, 0.22), busMat);
    rail.position.set(0, ph + 0.14, pd / 2 - 0.45);
    rootGroup.add(registerMesh(rail, "safety"));
    registerExplode(rail, 0, 0.0, 0.85);
  }

  targetRadius = meta.camRadius;
  targetElev = meta.camElev;
  targetAzim = meta.camAzim;
  applyExplode();
  applyHighlight();

  document.getElementById("design-badge").textContent = meta.label;
  document.getElementById("clock-badge").textContent = meta.clock;
}

function applyExplode() {
  for (const node of explodeNodes) {
    const base = node.userData.basePos;
    const vec = node.userData.explodeVec;
    node.position.set(
      base.x + vec.x * explodeFactor,
      base.y + vec.y * explodeFactor,
      base.z + vec.z * explodeFactor
    );
  }
}

function applyHighlight() {
  for (const [id, meshes] of subsystemMeshes.entries()) {
    const dim = selectedSubsystem && selectedSubsystem !== id;
    for (const m of meshes) {
      if (!m.material) continue;
      if (m.userData.baseOpacity === undefined) {
        m.userData.baseOpacity = m.material.opacity;
        m.userData.baseTransparent = m.material.transparent;
      }
      if (dim) {
        m.material.transparent = true;
        m.material.opacity = Math.min(m.userData.baseOpacity, 0.22);
      } else {
        m.material.transparent = m.userData.baseTransparent;
        m.material.opacity = m.userData.baseOpacity;
      }
    }
  }
}

function selectSubsystem(id) {
  selectedSubsystem = selectedSubsystem === id ? null : id;
  document.querySelectorAll(".sub-btn").forEach((btn) => {
    btn.classList.toggle("selected", btn.dataset.id === selectedSubsystem);
  });
  applyHighlight();

  const sub = SUBSYSTEMS.find((s) => s.id === selectedSubsystem);
  if (!sub) {
    document.getElementById("detail-clock").textContent = "Clock 1 / 2 / 3";
    document.getElementById("detail-title").textContent = "Laser-First Modular Reactor";
    document.getElementById("detail-body").textContent =
      "Every design shares one open dry-cooled balance-of-plant. Switch between the three designs above or swap the confinement core between Laser IFE, HTS Magnetic, and Pulsed FRC.";
    document.getElementById("detail-goal").textContent = "Near-zero water";
    document.getElementById("detail-challenge").textContent = "CH-01 to CH-10";
    document.getElementById("detail-link").href = "https://github.com/Colorado-Startups/fusion-reactor/tree/main/02_challenges";
    return;
  }
  document.getElementById("detail-clock").textContent = sub.clock;
  document.getElementById("detail-title").textContent = sub.name;
  document.getElementById("detail-body").textContent = sub.body;
  document.getElementById("detail-goal").textContent = sub.goal;
  document.getElementById("detail-challenge").textContent = sub.tag;
  document.getElementById("detail-link").href = REPO_BASE + sub.file;
}

// Build subsystem buttons.
const subList = document.getElementById("subsystem-list");
for (const sub of SUBSYSTEMS) {
  const btn = document.createElement("button");
  btn.type = "button";
  btn.className = "sub-btn";
  btn.dataset.id = sub.id;
  const labelSpan = document.createElement("span");
  labelSpan.className = "sub-label";
  const dotSpan = document.createElement("span");
  dotSpan.className = "dot";
  dotSpan.style.background = sub.colorHex;
  labelSpan.appendChild(dotSpan);
  labelSpan.appendChild(document.createTextNode(sub.name));
  const tagSpan = document.createElement("span");
  tagSpan.className = "tag";
  tagSpan.textContent = sub.tag;
  btn.appendChild(labelSpan);
  btn.appendChild(tagSpan);
  btn.addEventListener("click", () => selectSubsystem(sub.id));
  subList.appendChild(btn);
}

// Wire Design tabs.
document.querySelectorAll(".tab").forEach((tab) => {
  tab.addEventListener("click", () => {
    activeDesign = tab.dataset.design;
    document.querySelectorAll(".tab").forEach((t) => {
      const isAct = t === tab;
      t.classList.toggle("active", isAct);
      t.setAttribute("aria-selected", String(isAct));
    });
    buildScene();
  });
});

// Wire Pathway pills.
document.querySelectorAll(".pill").forEach((pill) => {
  pill.addEventListener("click", () => {
    activePathway = pill.dataset.pathway;
    document.querySelectorAll(".pill").forEach((p) => {
      const isAct = p === pill;
      p.classList.toggle("active", isAct);
      p.setAttribute("aria-pressed", String(isAct));
    });
    buildScene();
  });
});

// Controls.
const explodeRange = document.getElementById("explode-range");
const explodeValue = document.getElementById("explode-value");
explodeRange.addEventListener("input", () => {
  explodeFactor = Number(explodeRange.value) / 100;
  explodeValue.textContent = `${explodeRange.value}%`;
  applyExplode();
});

const pulseBtn = document.getElementById("toggle-pulses");
pulseBtn.addEventListener("click", () => {
  pulsesOn = !pulsesOn;
  pulseBtn.setAttribute("aria-pressed", String(pulsesOn));
  pulseBtn.textContent = pulsesOn ? "Pulses: On" : "Pulses: Off";
});

document.getElementById("reset-camera").addEventListener("click", () => {
  const meta = DESIGN_META[activeDesign];
  targetRadius = meta.camRadius;
  targetElev = meta.camElev;
  targetAzim = meta.camAzim;
});

// Drag orbit + wheel zoom.
let dragging = false;
let lastX = 0;
let lastY = 0;
canvas.addEventListener("pointerdown", (e) => {
  dragging = true;
  lastX = e.clientX;
  lastY = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener("pointermove", (e) => {
  if (!dragging) return;
  const dx = e.clientX - lastX;
  const dy = e.clientY - lastY;
  lastX = e.clientX;
  lastY = e.clientY;
  targetAzim -= dx * 0.008;
  targetElev = Math.max(0.08, Math.min(1.25, targetElev + dy * 0.006));
});
const endDrag = () => { dragging = false; };
canvas.addEventListener("pointerup", endDrag);
canvas.addEventListener("pointercancel", endDrag);
canvas.addEventListener("lostpointercapture", endDrag);
canvas.addEventListener("wheel", (e) => {
  e.preventDefault();
  targetRadius = Math.max(3.6, Math.min(22, targetRadius + e.deltaY * 0.008));
}, { passive: false });

function resize() {
  const rect = canvas.parentElement.getBoundingClientRect();
  const w = Math.max(320, rect.width);
  const h = Math.max(380, rect.height);
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
window.addEventListener("resize", resize);

buildScene();
resize();

const reducedMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const clock = new THREE.Clock();

function animate() {
  requestAnimationFrame(animate);
  const t = clock.getElapsedTime();

  camRadius += (targetRadius - camRadius) * 0.08;
  camElev += (targetElev - camElev) * 0.08;
  camAzim += (targetAzim - camAzim) * 0.08;

  const yLook = activeDesign === "open_lab_micro" ? 1.1 : 1.5;
  camera.position.set(
    Math.sin(camAzim) * Math.cos(camElev) * camRadius,
    yLook + Math.sin(camElev) * camRadius,
    Math.cos(camAzim) * Math.cos(camElev) * camRadius
  );
  camera.lookAt(0, yLook, 0);

  if (pulsesOn && !reducedMotion) {
    const wave = 0.55 + 0.45 * Math.sin(t * 3.1);
    for (const m of pulseMeshes) {
      if (m.material && m.material.emissiveIntensity !== undefined) {
        m.material.emissiveIntensity = 0.45 + wave * 0.7;
      }
    }
  } else {
    for (const m of pulseMeshes) {
      if (m.material && m.material.emissiveIntensity !== undefined) {
        m.material.emissiveIntensity = m.userData.subsystemId === "core" ? 0.95 : 0.55;
      }
    }
  }

  renderer.render(scene, camera);
}
animate();
