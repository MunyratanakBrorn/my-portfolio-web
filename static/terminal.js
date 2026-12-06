(() => {
  const el = document.getElementById("term-body");
  if (!el) return;

  let lines = [];
  try { lines = JSON.parse(el.dataset.lines); } catch (e) { return; }

  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  function row(cls) {
    const d = document.createElement("div");
    d.className = cls || "t-row";
    el.appendChild(d);
    return d;
  }

  function promptRow() {
    const r = row("t-row");
    r.innerHTML = '<span class="t-prompt">$</span> <span class="t-cmd"></span><span class="t-cursor"></span>';
    return r;
  }

  async function run() {
    for (const [cmd, out] of lines) {
      const r = promptRow();
      const c = r.querySelector(".t-cmd");
      const cur = r.querySelector(".t-cursor");
      if (reduce) {
        c.textContent = cmd;
      } else {
        await sleep(350);
        for (const ch of cmd) {
          c.textContent += ch;
          await sleep(40 + Math.random() * 60);
        }
        await sleep(280);
      }
      cur.remove();
      const o = row("t-row t-out");
      o.textContent = out;
      if (!reduce) await sleep(450);
    }
    promptRow();
  }

  run();
})();
