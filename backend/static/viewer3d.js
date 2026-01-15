const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1.5, 0.1, 1000);
camera.position.set(300, 300, 300);

const renderer = new THREE.WebGLRenderer({
  canvas: document.getElementById("viewer3d"),
  antialias: true
});
renderer.setSize(500, 350);

const controls = new THREE.OrbitControls(camera, renderer.domElement);

const light = new THREE.DirectionalLight(0xffffff, 1);
light.position.set(1, 1, 1);
scene.add(light);

// Ejemplo panel
function addPanel(w, h, t, x, y, z) {
  const geo = new THREE.BoxGeometry(w, t, h);
  const mat = new THREE.MeshStandardMaterial({ color: 0x888888 });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.position.set(x, y, z);
  mesh.userData = { w, h, t };
  scene.add(mesh);
  return mesh;
}

function animate() {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
}
animate();
let scene, camera, renderer, controls;
let panels = [];
let sectionEnabled = false;

init();
animate();

function init() {
  scene = new THREE.Scene();
  scene.background = new THREE.Color(0x111111);

  camera = new THREE.PerspectiveCamera(45, 600 / 400, 1, 5000);
  camera.position.set(400, 300, 400);

  renderer = new THREE.WebGLRenderer({
    canvas: document.getElementById("viewer3d"),
    antialias: true
  });
  renderer.setSize(600, 400);

  controls = new THREE.OrbitControls(camera, renderer.domElement);

  const light = new THREE.DirectionalLight(0xffffff, 1);
  light.position.set(1, 1, 1);
  scene.add(light);

  scene.add(new THREE.AmbientLight(0xffffff, 0.4));

  createPanels();
}
function createPanels() {
  const material = new THREE.MeshStandardMaterial({
    color: 0x888888,
    metalness: 0.1,
    roughness: 0.6
  });

  // Lateral
  addPanel(300, 15, 300, -150, 150, 0, "Lateral");

  // Tapa
  addPanel(290, 15, 300, 0, 300, 0, "Tapa");

  // Base
  addPanel(290, 15, 300, 0, 0, 0, "Base");
}

function addPanel(w, t, h, x, y, z, name) {
  const geo = new THREE.BoxGeometry(w, t, h);
  const mesh = new THREE.Mesh(geo, geo.material || new THREE.MeshStandardMaterial());
  mesh.position.set(x, y, z);
  mesh.userData = { name, w, h, t, assembled: { x, y, z } };
  scene.add(mesh);
  panels.push(mesh);
}
function setExploded() {
  panels.forEach((p, i) => {
    p.position.x += i * 40;
    p.position.y += i * 20;
  });
}

function setAssembled() {
  panels.forEach(p => {
    p.position.set(
      p.userData.assembled.x,
      p.userData.assembled.y,
      p.userData.assembled.z
    );
  });
}