
const API = "http://localhost:8000";

function getFormData() {
  const form = document.getElementById("cajonForm");
  const data = Object.fromEntries(new FormData(form));
  data.double_front = form.double_front.checked;
  return data;
}

async function exportPDF() {
  const res = await fetch(API + "/export/pdf", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(getFormData())
  });
  download(res, "cajon_tecnico.pdf");
}

async function exportDXF() {
  const res = await fetch(API + "/export/dxf", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(getFormData())
  });
  download(res, "cajon_paneles.dxf");
}

async function download(res, filename) {
  const blob = await res.blob();
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  async function exportProject() {
  const res = await fetch(API + "/export/project", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(getFormData())
  });

  const data = await res.json();
  alert("Proyecto guardado en:\n" + data.project_path);
    
  }
  let presets = {};

async function loadPresets() {
  const res = await fetch("/presets/drivers");
  presets = await res.json();
}

function applyPreset() {
  const id = document.getElementById("driverSelect").value;
  if (!id) return;

  const p = presets[id];

  document.querySelector('[name="driver_displacement_l"]').value =
    p.displacement_l;

  document.querySelector('[name="net_volume_l"]').value =
    p.sealed_volume_l.ideal;
}

loadPresets();
let materials = {};

async function loadMaterials() {
  const res = await fetch("/presets/materials");
  materials = await res.json();

  const sel = document.getElementById("materialSelect");
  for (const id in materials) {
    sel.innerHTML += `<option value="${id}">${materials[id].name}</option>`;
  }
}

function applyMaterial() {
  const id = document.getElementById("materialSelect").value;
  const m = materials[id];

  document.querySelector('[name="material_thickness_mm"]').value =
    m.default_thickness_mm;
}

loadMaterials();
}
