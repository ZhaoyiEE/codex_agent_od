const form = document.getElementById('detect-form');
const statusEl = document.getElementById('status');
const submitBtn = document.getElementById('submit-btn');
const confInput = document.getElementById('conf');
const confValue = document.getElementById('conf-value');
const results = document.getElementById('results');
const meta = document.getElementById('meta');

confInput.addEventListener('input', () => {
  confValue.textContent = Number(confInput.value).toFixed(2);
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  statusEl.textContent = '检测中，请稍候...';
  submitBtn.disabled = true;

  const fd = new FormData(form);

  try {
    const res = await fetch('/api/detect', { method: 'POST', body: fd });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.detail || '检测失败');
    }

    document.getElementById('original').src = data.originalUrl;
    document.getElementById('annotated').src = data.annotatedUrl;
    document.getElementById('summary').textContent =
      `模型: ${data.model} | 目标数: ${data.detections.length} | 推理: ${data.inferenceMs}ms`;
    document.getElementById('boxes').textContent = JSON.stringify(data.detections, null, 2);

    results.hidden = false;
    meta.hidden = false;
    statusEl.textContent = '检测完成';
  } catch (err) {
    statusEl.textContent = `错误: ${err.message}`;
  } finally {
    submitBtn.disabled = false;
  }
});
