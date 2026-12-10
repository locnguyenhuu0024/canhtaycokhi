const byId = (id) => document.getElementById(id);
const configForm = byId("configuration");
const fields = [...configForm.querySelectorAll('input[type="number"]')];
const autoRing = byId("auto-ring");
const ringInput = byId("ring_teeth");
const planetCount = byId("planet_count");
const usePlanetCount = byId("use-planet-count");
const status = byId("form-status");
const motion = byId("motion");
const exportButton = byId("export");
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
const tau = 2 * Math.PI;
const colors = {sun: "#a14420", planet: "#147267", ring: "#485c77", carrier: "#65723f", tip: "#77507e"};
const format = new Intl.NumberFormat("vi-VN", {maximumSignificantDigits: 6});
const scientific = new Intl.NumberFormat("vi-VN", {notation: "scientific", maximumSignificantDigits: 5});
const number = (value) => {
  if (value === null) return "—";
  const magnitude = Math.abs(value);
  return (magnitude >= 1e6 || (magnitude > 0 && magnitude < 0.001) ? scientific : format).format(value || 0);
};

let result = null;
let pending = false;
let dirty = false;
let playing = false;
let frame = 0;
let lastTimestamp = null;
let angles = {sun: 0, planet: 0, carrier: 0};
let timeScale = 1;
let example;

function setStatus(message, error = false) {
  status.textContent = message;
  status.dataset.error = error;
}

function setPlaying(enabled) {
  playing = enabled;
  motion.textContent = enabled ? "Tạm dừng" : "Chạy";
  lastTimestamp = null;
  cancelAnimationFrame(frame);
  if (enabled) frame = requestAnimationFrame(animate);
}

function animate(timestamp) {
  const rates = result.performance.first_stage_rates_rad_s;
  const dt = lastTimestamp === null ? 0 : Math.min((timestamp - lastTimestamp) / 1000, 0.08);
  lastTimestamp = timestamp;
  for (const key of Object.keys(angles)) angles[key] = (angles[key] + rates[key] * dt * timeScale) % tau;
  drawKinematics(result.geometry, result.configuration.planet_count);
  frame = requestAnimationFrame(animate);
}

function prepareCanvas(id) {
  const canvas = byId(id);
  const context = canvas.getContext("2d");
  const density = Math.min(window.devicePixelRatio || 1, 2);
  const width = 400;
  const height = 320;
  if (canvas.width !== width * density || canvas.height !== height * density) {
    canvas.width = width * density;
    canvas.height = height * density;
  }
  context.setTransform(density, 0, 0, density, 0, 0);
  context.clearRect(0, 0, width, height);
  context.translate(width / 2, height / 2);
  for (let x = -192; x <= 192; x += 16) {
    for (let y = -144; y <= 144; y += 16) {
      context.fillStyle = "#cbd8ce";
      context.fillRect(x, y, 1.2, 1.2);
    }
  }
  return context;
}

function circle(ctx, x, y, radius, color, width = 1.5, dash = [], fill = null) {
  if (radius <= 0) return;
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, tau);
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.setLineDash(dash);
  ctx.stroke();
  ctx.setLineDash([]);
}

function segment(ctx, x1, y1, x2, y2, color, width) {
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.stroke();
}

function marker(ctx, x, y, radius, angle, color) {
  const deltaX = radius * Math.cos(angle);
  const deltaY = -radius * Math.sin(angle);
  segment(ctx, x, y, x + deltaX, y + deltaY, color, 2);
  circle(ctx, x + deltaX, y + deltaY, 2.6, color, 1, [], color);
}

function drawKinematics(geometry, count) {
  const ctx = prepareCanvas("kinematics");
  if (!geometry.usable) return;
  const scale = 126 / geometry.ring.root_radius_mm;
  const ring = geometry.ring.pitch_radius_mm * scale;
  const orbit = geometry.center_distance_mm * scale;
  const sun = geometry.sun.pitch_radius_mm * scale;
  const planet = geometry.planet.pitch_radius_mm * scale;
  circle(ctx, 0, 0, geometry.ring.root_radius_mm * scale, colors.ring, 1);
  circle(ctx, 0, 0, ring, colors.ring, 2);
  circle(ctx, 0, 0, orbit, colors.carrier, 1, [3, 5]);
  for (let tick = 0; tick < 12; tick++) {
    const angle = tick * tau / 12;
    segment(ctx, ring * Math.cos(angle), -ring * Math.sin(angle),
      (ring + 5) * Math.cos(angle), -(ring + 5) * Math.sin(angle), colors.ring, 1);
  }
  for (let planetIndex = 0; planetIndex < count; planetIndex++) {
    const offset = planetIndex * tau / count;
    const angle = angles.carrier + offset;
    const x = orbit * Math.cos(angle);
    const y = -orbit * Math.sin(angle);
    segment(ctx, 0, 0, x, y, colors.carrier, 2.5);
    circle(ctx, x, y, planet, colors.planet, 1.7, [], "#d2eee5");
    marker(ctx, x, y, planet * .78, angles.planet + offset, colors.planet);
  }
  circle(ctx, 0, 0, sun, colors.sun, 1.7, [], "#fae2ce");
  marker(ctx, 0, 0, sun * .78, angles.sun, colors.sun);
}

function drawInvolute(layout, points) {
  const ctx = prepareCanvas("involute");
  const sun = layout.sun;
  const scale = 126 / sun.addendum_radius_mm;
  circle(ctx, 0, 0, sun.addendum_radius_mm * scale, colors.tip, 1.4, [8, 4]);
  circle(ctx, 0, 0, sun.pitch_radius_mm * scale, colors.planet, 1.6);
  circle(ctx, 0, 0, sun.base_radius_mm * scale, colors.ring, 1.4, [3, 4]);
  circle(ctx, 0, 0, sun.root_radius_mm * scale, colors.carrier, 1.3, [1, 3]);
  ctx.beginPath();
  ctx.moveTo(points[0][0] * scale, -points[0][1] * scale);
  for (const [x, y] of points.slice(1)) ctx.lineTo(x * scale, -y * scale);
  ctx.strokeStyle = colors.sun;
  ctx.lineWidth = 3.4;
  ctx.stroke();
}

function replaceList(id, entries) {
  byId(id).replaceChildren(...entries.map(([text, error]) => {
    const item = document.createElement("li");
    item.textContent = text;
    item.dataset.error = Boolean(error);
    return item;
  }));
}

function render(record) {
  result = record;
  dirty = false;
  angles = {sun: 0, planet: 0, carrier: 0};
  const {geometry, performance, configuration: config} = record;
  const {sun_teeth: sun, planet_teeth: planet, ring_teeth: ring, planet_count: count, stages} = config;
  const values = performance ? [
    number(performance.total_ratio) + " : 1",
    number(performance.output_rpm) + " rpm",
    number(performance.estimated_output_torque_nm) + " N·m",
    number(100 * performance.total_efficiency) + " %",
  ] : ["—", "—", "—", "—"];
  ["ratio", "speed", "torque", "efficiency-result"].forEach((id, index) => {
    byId(id).textContent = values[index];
  });

  const messages = {
    ring_relation: "Lỗi hình học đồng tâm. Ring cần " + geometry.required_ring_teeth + " răng.",
    equal_spacing_phase: "Không lắp đều được " + count + " Planet. (" + sun + " + " + ring +
      ") chia cho " + count + " dư " + geometry.phase_remainder + ".",
    nonpositive_radius: "Lỗi hình học danh nghĩa. Có vòng đỉnh hoặc vòng chân với bán kính không dương.",
    tip_envelopes: "Không đạt tiêu chí khe hở. Hai bao vòng đỉnh Planet tiếp xúc hoặc chồng lấn trong dung sai số.",
    mechanical_review: "Cần kiểm tra undercut, internal interference, contact ratio, backlash, hình học chân răng, dung sai và kết cấu chịu tải.",
  };
  const diagnostics = geometry.diagnostics.map((item) => [messages[item.code], item.severity === "error"]);
  if (geometry.usable) diagnostics.unshift(["Đạt các kiểm tra hình học danh nghĩa trong mô hình."]);
  if (performance && config.input_rpm === 0) {
    diagnostics.push(["Ở 0 rpm, công suất bằng 0. Hệ số mômen là phép ngoại suy danh nghĩa và cần phép đo riêng để đánh giá mômen giữ."]);
  }
  replaceList("diagnostics", diagnostics);

  const steps = [
    "Đồng tâm: Zᵣ = Zₛ + 2Zₚ → " + sun + " + 2 × " + planet + " = " + geometry.required_ring_teeth + "; nhập " + ring + ".",
    "Phase: (" + sun + " + " + ring + ") mod " + count + " = " + geometry.phase_remainder + ". Các tâm nằm trên bán kính a = m(Zₛ + Zₚ)/2 = " + number(geometry.center_distance_mm) + " mm.",
    geometry.adjacent_axis_distance_mm === null ? "Có một Planet nên không có cặp kề." :
      "Khe hở bao đỉnh: 2a sin(π/N) − m(Zₚ + 2) = " + number(geometry.adjacent_axis_distance_mm) +
      " − " + number(2 * geometry.planet.addendum_radius_mm) + " = " + number(geometry.planet_clearance_mm) + " mm.",
    "Vòng chia d = mZ; vòng cơ sở dᵦ = d cos α. Vòng đỉnh và chân đảo hướng offset với Ring nội tiếp.",
  ];
  if (performance) {
    const rates = performance.first_stage_rates_rad_s;
    steps.push(
      "Willis: (ωₛ − ω꜀)Zₛ + (ωᵣ − ω꜀)Zᵣ = 0. Ring cố định nên i = 1 + Zᵣ/Zₛ = " + number(performance.stage_ratio) + ".",
      "Tầng đầu (rad/s): Sun " + number(rates.sun) + ", Planet " + number(rates.planet) +
        ", Ring 0, Carrier " + number(rates.carrier) + ". Planet tự quay theo (ωₚ − ω꜀)Zₚ = −(ωₛ − ω꜀)Zₛ.",
      "Nối " + stages + " tầng: iₜ = iⁿ = " + number(performance.total_ratio) + "; ηₜ = ηⁿ = " + number(performance.total_efficiency) +
        ". Tốc độ đầu ra = " + number(config.input_rpm) + " / " + number(performance.total_ratio) + " = " + number(performance.output_rpm) + " rpm.",
      "Mômen lý tưởng = iₜ Tᵢₙ = " + number(performance.ideal_output_torque_nm) + " N·m. Nhân ηₜ cho ước tính " +
        number(performance.estimated_output_torque_nm) + " N·m.",
      "P = T|ω|, với ω = 2π × rpm / 60. Công suất đầu vào " + number(performance.input_power_w) +
        " W, đầu ra " + number(performance.output_power_w) + " W.",
    );
  }
  replaceList("steps", steps.map((step) => [step]));

  byId("diameters").replaceChildren(...[["Sun", geometry.sun], ["Planet", geometry.planet], ["Ring", geometry.ring]].map(([name, circles]) => {
    const row = document.createElement("tr");
    const heading = document.createElement("th");
    heading.scope = "row";
    heading.textContent = name;
    row.append(heading);
    for (const key of ["pitch_radius_mm", "base_radius_mm", "addendum_radius_mm", "root_radius_mm"]) {
      const cell = row.insertCell();
      cell.textContent = circles[key] > 0 ? number(2 * circles[key]) : "—";
    }
    return row;
  }));

  drawKinematics(geometry, count);
  drawInvolute(geometry, record.sun_involute_xy_mm);
  const speed = performance ? Math.max(...Object.values(performance.first_stage_rates_rad_s).map(Math.abs)) : 0;
  timeScale = speed ? Math.min(1, 1.6 / speed) : 1;
  motion.disabled = speed === 0;
  setPlaying(speed !== 0 && !reducedMotion.matches);
  byId("motion-note").textContent = !performance ? "Sửa các lỗi hình học để xem mô phỏng động học." :
    speed === 0 ? "Đầu vào ở 0 rpm. Tất cả phần tử đứng yên." :
      "Vòng chia và dấu chỉ hướng quay. Tốc độ phát bằng " + number(timeScale) + " lần vận tốc mô hình.";
  exportButton.disabled = false;
  const suggestion = record.suggested_planet_count;
  usePlanetCount.hidden = suggestion == null;
  if (suggestion != null) usePlanetCount.textContent = "Tính với " + suggestion + " Planet";
  const firstError = geometry.diagnostics.find((item) => item.severity === "error");
  setStatus(firstError ? messages[firstError.code] : "Đã tính theo cấu hình hiện tại.", Boolean(firstError));
}

function syncRing() {
  ringInput.readOnly = autoRing.checked;
  ringInput.removeAttribute("aria-invalid");
  if (!autoRing.checked) return;
  const sun = byId("sun_teeth");
  const planet = byId("planet_teeth");
  ringInput.value = sun.validity.valid && planet.validity.valid
    ? sun.valueAsNumber + 2 * planet.valueAsNumber : "";
}

function fillExample() {
  for (const field of fields) {
    field.value = example.configuration[field.name];
    field.removeAttribute("aria-invalid");
  }
  autoRing.checked = true;
  syncRing();
  render(example);
}

function markDirty(message = "Đã sửa cấu hình. Chọn Tính kết quả để cập nhật.") {
  if (!dirty) {
    dirty = true;
    motion.disabled = true;
    exportButton.disabled = true;
    usePlanetCount.hidden = true;
    setPlaying(false);
  }
  setStatus(message);
}

const fieldMessages = {
  pressure_angle_deg: "Góc áp lực phải lớn hơn 0° và nhỏ hơn 90°.",
  efficiency: "Hiệu suất phải lớn hơn 0 và không vượt quá 1.",
};

configForm.addEventListener("input", (event) => {
  event.target.removeAttribute("aria-invalid");
  if ([autoRing, byId("sun_teeth"), byId("planet_teeth")].includes(event.target)) syncRing();
  markDirty();
});
configForm.addEventListener("invalid", (event) => {
  event.target.setAttribute("aria-invalid", "true");
  setStatus("Kiểm tra các ô được đánh dấu. Kết quả cũ đang được giữ.", true);
}, true);
configForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (pending) return;
  if (autoRing.checked && ringInput.valueAsNumber > Number(ringInput.max)) {
    ringInput.setAttribute("aria-invalid", "true");
    setStatus("Ring cần " + ringInput.value + " răng, vượt giới hạn " + ringInput.max +
      ". Giảm số răng Sun hoặc Planet rồi tính lại.", true);
    return;
  }
  pending = true;
  const config = Object.fromEntries(fields.map((field) => [field.name, field.valueAsNumber]));
  const controls = byId("controls");
  controls.disabled = true;
  markDirty("Đang tính…");
  let invalidField;
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(config),
    });
    const data = await response.json();
    if (response.ok) {
      render(data);
    } else if (response.status === 422) {
      invalidField = fields.find((field) => field.name === data.field);
      invalidField?.setAttribute("aria-invalid", "true");
      setStatus(fieldMessages[data.field] ?? "Đầu vào nằm ngoài miền giá trị hỗ trợ.", true);
    } else {
      throw new Error("Analysis request failed");
    }
  } catch {
    setStatus("Không lấy được kết quả. Kiểm tra server Python và thử lại.", true);
  } finally {
    pending = false;
    controls.disabled = false;
    invalidField?.focus();
  }
});

byId("example").addEventListener("click", fillExample);
usePlanetCount.addEventListener("click", () => {
  planetCount.value = result.suggested_planet_count;
  configForm.requestSubmit();
});
motion.addEventListener("click", () => setPlaying(!playing));
reducedMotion.addEventListener("change", (event) => {
  if (event.matches) setPlaying(false);
});
exportButton.addEventListener("click", () => {
  const url = URL.createObjectURL(new Blob([JSON.stringify(result, null, 2) + "\n"], {type: "application/json"}));
  const link = document.createElement("a");
  link.href = url;
  link.download = "ram-r01-gearbox-simulation.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});

try {
  const response = await fetch("/api/example");
  if (!response.ok) throw new Error("Example request failed");
  example = await response.json();
  fillExample();
  byId("controls").disabled = false;
} catch {
  setStatus("Không tải được cấu hình mẫu. Kiểm tra server Python rồi tải lại trang.", true);
}
