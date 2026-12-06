// Soft pulses of light travelling along the background grid, like signals on PCB traces.
(() => {
  const canvas = document.getElementById("circuit");
  if (!canvas) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  const ctx = canvas.getContext("2d");
  const CELL = 48;
  const TRAIL = 22;
  const COUNT = 12;
  const SPEED = 1.1;
  let w = 0, h = 0, pulses = [];

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = window.innerWidth;
    h = window.innerHeight;
    canvas.width = w * dpr;
    canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  const dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]];

  function spawn() {
    const d = dirs[Math.floor(Math.random() * 4)];
    return {
      x: Math.floor(Math.random() * (w / CELL)) * CELL,
      y: Math.floor(Math.random() * (h / CELL)) * CELL,
      dx: d[0],
      dy: d[1],
      trail: [],
      life: 400 + Math.random() * 500,
    };
  }

  function step(p) {
    p.x += p.dx * SPEED;
    p.y += p.dy * SPEED;
    p.life--;
    p.trail.push([p.x, p.y]);
    if (p.trail.length > TRAIL) p.trail.shift();

    // At a grid crossing, sometimes turn 90 degrees.
    const onX = Math.abs(p.x / CELL - Math.round(p.x / CELL)) < SPEED / CELL;
    const onY = Math.abs(p.y / CELL - Math.round(p.y / CELL)) < SPEED / CELL;
    if (onX && onY && Math.random() < 0.3) {
      p.x = Math.round(p.x / CELL) * CELL;
      p.y = Math.round(p.y / CELL) * CELL;
      if (p.dx !== 0) { p.dx = 0; p.dy = Math.random() < 0.5 ? 1 : -1; }
      else { p.dy = 0; p.dx = Math.random() < 0.5 ? 1 : -1; }
    }
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    for (let i = 0; i < pulses.length; i++) {
      const p = pulses[i];
      step(p);
      for (let t = 1; t < p.trail.length; t++) {
        const a = (t / p.trail.length) * 0.55;
        ctx.strokeStyle = "rgba(255,107,107," + a.toFixed(3) + ")";
        ctx.lineWidth = 1.5;
        ctx.beginPath();
        ctx.moveTo(p.trail[t - 1][0], p.trail[t - 1][1]);
        ctx.lineTo(p.trail[t][0], p.trail[t][1]);
        ctx.stroke();
      }
      ctx.fillStyle = "rgba(255,150,150,0.9)";
      ctx.beginPath();
      ctx.arc(p.x, p.y, 2, 0, Math.PI * 2);
      ctx.fill();
      if (p.life <= 0 || p.x < -CELL || p.y < -CELL || p.x > w + CELL || p.y > h + CELL) {
        pulses[i] = spawn();
      }
    }
    requestAnimationFrame(draw);
  }

  resize();
  pulses = Array.from({ length: COUNT }, spawn);
  window.addEventListener("resize", resize);
  requestAnimationFrame(draw);
})();
