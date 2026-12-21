const slider = document.querySelector('#time');
const area = document.querySelector('#positive');
const back = document.querySelector('#negative');
const dot = document.querySelector('#marker');
function update() {
  const t = Number(slider.value);
  const v = 4 - 2*t;
  const x = 40 + 64*t;
  const y = 104 - 18*v;
  dot.setAttribute('cx', x);
  dot.setAttribute('cy', y);
  document.querySelector('#seconds').textContent = t.toFixed(1) + ' 秒';
  let result = '速度 ' + v.toFixed(1) + ' m/s　' + (t === 2 ? '停止' : t < 2 ? '右向き' : '左向き');
  if (document.querySelector('[aria-current]').getAttribute('href') === 'displacement.html') {
    area.setAttribute('d', 'M40 104V32L' + Math.min(x,168) + ' ' + Math.min(y,104) + 'V104Z');
    back.setAttribute('d', t > 2 ? 'M168 104L' + x + ' ' + y + 'V104Z' : '');
    const displacement = 4*t - t*t;
    const distance = t <= 2 ? displacement : 8 - displacement;
    result = '変位 ' + displacement.toFixed(2) + ' m　移動距離 ' + distance.toFixed(2) + ' m';
  }
  document.querySelector('output').textContent = result;
}
slider.addEventListener('input', update);
update();
