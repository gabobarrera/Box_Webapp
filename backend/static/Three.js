const raycaster = new THREE.Raycaster();
const mouse = new THREE.Vector2();

window.addEventListener("mousemove", e => {
  mouse.x = (e.offsetX / renderer.domElement.clientWidth) * 2 - 1;
  mouse.y = -(e.offsetY / renderer.domElement.clientHeight) * 2 + 1;

  raycaster.setFromCamera(mouse, camera);
  const hits = raycaster.intersectObjects(scene.children);

  if (hits.length > 0) {
    const d = hits[0].object.userData;
    showTooltip(`${d.w} × ${d.h} × ${d.t} mm`);
  }
});
const clipPlane = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 0);
renderer.localClippingEnabled = true;
function toggleSection() {
  sectionEnabled = !sectionEnabled;

  panels.forEach(p => {
    p.material.clippingPlanes = sectionEnabled ? [clipPlane] : [];
    p.material.needsUpdate = true;
  });
}
function animate() {
  requestAnimationFrame(animate);
  renderer.render(scene, camera);
}