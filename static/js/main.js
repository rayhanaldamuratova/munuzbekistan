document.addEventListener('DOMContentLoaded', () => {

  // ── Theme toggle ──────────────────────────────────────────
  const html = document.documentElement;
  const themeBtn = document.getElementById('themeToggle');
  const saved = localStorage.getItem('theme') || 'dark';
  html.setAttribute('data-theme', saved);

  if (themeBtn) {
    themeBtn.addEventListener('click', () => {
      const next = html.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      html.setAttribute('data-theme', next);
      localStorage.setItem('theme', next);
    });
  }

  // ── Nav toggle ────────────────────────────────────────────
  const navToggle = document.getElementById('navToggle');
  const navLinks  = document.querySelector('.nav-links');
  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => navLinks.classList.toggle('open'));
    document.addEventListener('click', e => {
      if (!navToggle.contains(e.target) && !navLinks.contains(e.target))
        navLinks.classList.remove('open');
    });
  }

  // ── Auto-dismiss messages ─────────────────────────────────
  document.querySelectorAll('.message').forEach(msg => {
    setTimeout(() => {
      msg.style.transition = 'opacity 0.4s';
      msg.style.opacity = '0';
      setTimeout(() => msg.remove(), 400);
    }, 4000);
  });

  // ── Star canvas ───────────────────────────────────────────
  document.querySelectorAll('.star-canvas').forEach(c => initStars(c));
});

function initStars(canvas) {
  const ctx = canvas.getContext('2d');
  let w, h, stars = [];
  let mouse = { x: -9999, y: -9999 };

  function resize() {
    w = canvas.width  = canvas.offsetWidth;
    h = canvas.height = canvas.offsetHeight;
  }

  function makeStars() {
    stars = [];
    const count = Math.min(Math.floor((w * h) / 5000), 200);
    for (let i = 0; i < count; i++) {
      stars.push({
        x:  Math.random() * w,
        y:  Math.random() * h,
        r:  Math.random() * 2.5 + 0.8,   // bigger: was 1.4 + 0.2
        a:  Math.random() * 0.85 + 0.2,   // brighter: was 0.6 + 0.1
        dx: (Math.random() - 0.5) * 0.3,
        dy: (Math.random() - 0.5) * 0.3,
      });
    }
  }

  const parent = canvas.parentElement;
  parent.addEventListener('mousemove', e => {
    const rect = canvas.getBoundingClientRect();
    mouse.x = e.clientX - rect.left;
    mouse.y = e.clientY - rect.top;
  });
  parent.addEventListener('mouseleave', () => { mouse.x = -9999; mouse.y = -9999; });

  function draw() {
    ctx.clearRect(0, 0, w, h);
    for (let i = 0; i < stars.length; i++) {
      const s = stars[i];

      // Mouse repulsion
      const mdx = s.x - mouse.x, mdy = s.y - mouse.y;
      const md  = Math.sqrt(mdx * mdx + mdy * mdy);
      if (md < 120) { s.x += (mdx / md) * 2; s.y += (mdy / md) * 2; }

      s.x += s.dx; s.y += s.dy;
      if (s.x < 0) s.x = w; if (s.x > w) s.x = 0;
      if (s.y < 0) s.y = h; if (s.y > h) s.y = 0;

      // Connections
      for (let j = i + 1; j < stars.length; j++) {
        const t = stars[j];
        const dx = s.x - t.x, dy = s.y - t.y;
        const d  = Math.sqrt(dx * dx + dy * dy);
        if (d < 130) {
          ctx.beginPath();
          ctx.strokeStyle = `rgba(26,110,245,${0.22 * (1 - d / 130)})`;
          ctx.lineWidth = 0.7;
          ctx.moveTo(s.x, s.y); ctx.lineTo(t.x, t.y);
          ctx.stroke();
        }
      }

      // Star dot with glow
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(140, 190, 255, ${s.a})`;
      ctx.fill();

      // Glow effect on larger stars
      if (s.r > 1.8) {
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r * 2.5, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(26,110,245,${s.a * 0.15})`;
        ctx.fill();
      }
    }
    requestAnimationFrame(draw);
  }

  resize(); makeStars(); draw();
  window.addEventListener('resize', () => { resize(); makeStars(); });
}
