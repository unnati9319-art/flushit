(() => {
  'use strict';

  /* ---------- Scroll Progress Hairline ---------- */
  const progressBar = document.getElementById('scrollProgress');
  if (progressBar) {
    const updateProgress = () => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
      progressBar.style.width = `${pct}%`;
    };
    window.addEventListener('scroll', updateProgress, { passive: true });
    updateProgress();
  }

  /* ---------- Mobile Drawer ---------- */
  const menuBtn = document.getElementById('menuBtn');
  const drawer = document.getElementById('drawer');
  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', () => {
      const open = drawer.classList.toggle('is-open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    drawer.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        drawer.classList.remove('is-open');
        menuBtn.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* ---------- Subtle Reveals ---------- */
  const reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add('is-visible'));
  }

  /* ---------- Interactive 3D Studio ---------- */
  const VIEWERS = {
    exterior: {
      src: './viewer-exterior.html',
      title: '01 / Exterior Enclosure & Inline Pipe Mount',
      hint: 'Drag to orbit · Scroll to zoom · Right-drag to pan',
    },
    interior: {
      src: './viewer-interior.html',
      title: '02 / Internal Wiring, Rails & Component Inspector',
      hint: 'Click numbered components · Filter power & I2C rails',
    },
  };

  const iframe = document.getElementById('studioIframe');
  const poster = document.getElementById('studioPoster');
  const enterBtn = document.getElementById('studioEnterBtn');
  const studioTitle = document.getElementById('studioTitle');
  const studioHint = document.getElementById('studioHint');
  const studioFull = document.getElementById('studioFull');
  const studioTabs = document.querySelectorAll('.studio-tab');

  let activeMode = 'exterior';
  let loadedMode = null;

  function loadMode(mode) {
    const cfg = VIEWERS[mode];
    if (!cfg || !iframe) return;
    activeMode = mode;
    studioTabs.forEach((tab) => {
      const selected = tab.dataset.mode === mode;
      tab.classList.toggle('is-active', selected);
      tab.setAttribute('aria-selected', String(selected));
    });
    if (studioTitle) studioTitle.textContent = cfg.title;
    if (studioHint) studioHint.textContent = cfg.hint;
    if (studioFull) studioFull.href = cfg.src;

    if (loadedMode !== mode) {
      iframe.src = cfg.src;
      loadedMode = mode;
      if (poster) poster.classList.add('is-hidden');
    }
  }

  studioTabs.forEach((tab) => tab.addEventListener('click', () => loadMode(tab.dataset.mode)));
  if (enterBtn) enterBtn.addEventListener('click', () => loadMode(activeMode));

  const studioSection = document.getElementById('studio');
  if (studioSection && 'IntersectionObserver' in window) {
    const studioIO = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting) && !loadedMode) {
          loadMode('exterior');
          studioIO.disconnect();
        }
      },
      { rootMargin: '220px 0px' }
    );
    studioIO.observe(studioSection);
  }

  /* ---------- Exploded Architecture Swiss Index ---------- */
  const pins = document.querySelectorAll('[data-part]');
  const indexItems = document.querySelectorAll('.index-item');

  function activatePart(key) {
    pins.forEach((el) => el.classList.toggle('is-active', el.dataset.part === key));
    indexItems.forEach((item) => item.classList.toggle('is-active', item.dataset.item === key));
  }

  pins.forEach((el) => {
    el.addEventListener('click', () => activatePart(el.dataset.part));
  });
  indexItems.forEach((item) => {
    const btn = item.querySelector('.index-trigger');
    if (btn) btn.addEventListener('click', () => activatePart(item.dataset.item));
  });

  /* ---------- Sequence of Operation ---------- */
  const STEPS = [
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'SLEEP (< 1 µA)',
      coilClass: '',
      flow: 'IDLE',
      detail: 'Controller and DRV8837 remain asleep while the latching solenoid holds closed magnetically.',
      code: 'nSLEEP = LOW',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'IDLE (0 mA)',
      coilClass: '',
      flow: 'IDLE',
      detail: 'VL53L1X Time-of-Flight beam detects a person within the configured urinal distance window.',
      code: 'I2C 0x29 · DETECTED',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'IDLE (0 mA)',
      coilClass: '',
      flow: 'IDLE',
      detail: 'A 2 s dwell timer prevents walk-bys from triggering unintended water waste.',
      code: 'dwell >= 2000 ms',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'ARMING',
      coilClass: 'is-pulse',
      flow: 'IDLE',
      detail: 'Target clears the sensor zone after valid dwell; ESP32 schedules the flush cycle.',
      code: 'state → OPEN_PULSE',
    },
    {
      valve: 'OPEN',
      valveClass: 'is-open',
      coil: '+6V · 45 ms',
      coilClass: 'is-pulse',
      flow: 'STARTING',
      detail: 'DRV8837 wakes and drives a 45 ms forward pulse across OUT1/OUT2 to latch the valve open.',
      code: 'IN1=1  IN2=0  (45 ms)',
    },
    {
      valve: 'OPEN',
      valveClass: 'is-open',
      coil: 'LATCHED (0 mA)',
      coilClass: '',
      flow: 'COUNTING',
      detail: 'Inline ZJ-S201 verifies actual water delivery via a 10 kΩ / 10 kΩ divider into GPIO D34.',
      code: 'D34 ← ZJ-S201',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: '−6V · 45 ms',
      coilClass: 'is-pulse',
      flow: 'COMPLETE',
      detail: 'DRV8837 reverses polarity for 45 ms to latch the valve closed, then re-enters sleep.',
      code: 'IN1=0  IN2=1  (45 ms)',
    },
  ];

  const seqSteps = document.querySelectorAll('.seq-step');
  const telValve = document.getElementById('telValve');
  const telCoil = document.getElementById('telCoil');
  const telFlow = document.getElementById('telFlow');
  const seqText = document.getElementById('seqText');
  const seqCode = document.getElementById('seqCode');
  const seqPlayBtn = document.getElementById('seqPlayBtn');

  let seqIndex = 0;
  let seqTimer = null;

  function renderSeq(i) {
    seqIndex = i;
    const s = STEPS[i];
    if (!s) return;
    seqSteps.forEach((btn, idx) => btn.classList.toggle('is-active', idx === i));
    if (telValve) {
      telValve.textContent = s.valve;
      telValve.className = `tel-v ${s.valveClass}`;
    }
    if (telCoil) {
      telCoil.textContent = s.coil;
      telCoil.className = `tel-v ${s.coilClass}`;
    }
    if (telFlow) telFlow.textContent = s.flow;
    if (seqText) seqText.textContent = s.detail;
    if (seqCode) seqCode.textContent = s.code;
  }

  function stopSeq() {
    if (seqTimer !== null) {
      window.clearInterval(seqTimer);
      seqTimer = null;
    }
    if (seqPlayBtn) seqPlayBtn.textContent = 'Play Sequence';
  }

  seqSteps.forEach((btn, idx) => {
    btn.addEventListener('click', () => {
      stopSeq();
      renderSeq(idx);
    });
  });

  if (seqPlayBtn) {
    seqPlayBtn.addEventListener('click', () => {
      if (seqTimer !== null) {
        stopSeq();
        return;
      }
      seqPlayBtn.textContent = 'Pause Sequence';
      renderSeq((seqIndex + 1) % STEPS.length);
      seqTimer = window.setInterval(() => renderSeq((seqIndex + 1) % STEPS.length), 1500);
    });
  }
  renderSeq(0);

  /* ---------- Minimal Full-HD Lightbox ---------- */
  const GALLERY = [
    {
      src: './assets/cover_hero_urinal.jpg',
      title: 'FIG. 01 — Exterior Retrofit Concept',
      meta: '1152 × 864 · JPG',
    },
    {
      src: './assets/two_module_exploded.jpg',
      title: 'FIG. 02 — Exploded Two-Module Assembly',
      meta: '1152 × 864 · JPG',
    },
    {
      src: './assets/bucket_test_rig.jpg',
      title: 'FIG. 03 — Gravity-Fed Validation Rig',
      meta: '1152 × 864 · JPG',
    },
    {
      src: './assets/circuit-2d.png',
      title: 'FIG. 04 — 2D Circuit Blueprint',
      meta: '2200 × 1560 · PNG',
    },
  ];

  const lightbox = document.getElementById('lightbox');
  const lbImg = document.getElementById('lbImg');
  const lbTitle = document.getElementById('lbTitle');
  const lbMeta = document.getElementById('lbMeta');
  const lbDownload = document.getElementById('lbDownload');
  const lbClose = document.getElementById('lbClose');
  const lbPrev = document.getElementById('lbPrev');
  const lbNext = document.getElementById('lbNext');
  const lbZoomIn = document.getElementById('lbZoomIn');
  const lbZoomOut = document.getElementById('lbZoomOut');

  let lbIdx = 0;
  let lbScale = 1;

  function setZoom(s) {
    lbScale = s;
    if (lbImg) lbImg.style.transform = `scale(${lbScale})`;
  }

  function openLb(index) {
    lbIdx = ((index % GALLERY.length) + GALLERY.length) % GALLERY.length;
    const item = GALLERY[lbIdx];
    if (!item || !lightbox || !lbImg) return;
    setZoom(1);
    lbImg.src = item.src;
    lbImg.alt = item.title;
    if (lbTitle) lbTitle.textContent = item.title;
    if (lbMeta) lbMeta.textContent = item.meta;
    if (lbDownload) lbDownload.href = item.src;
    lightbox.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeLb() {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-lb]').forEach((el) => {
    el.addEventListener('click', () => openLb(Number(el.dataset.lb)));
  });

  if (lbClose) lbClose.addEventListener('click', closeLb);
  if (lbPrev) lbPrev.addEventListener('click', () => openLb(lbIdx - 1));
  if (lbNext) lbNext.addEventListener('click', () => openLb(lbIdx + 1));
  if (lbZoomIn) lbZoomIn.addEventListener('click', () => setZoom(Math.min(2.6, Number((lbScale + 0.35).toFixed(2)))));
  if (lbZoomOut) lbZoomOut.addEventListener('click', () => setZoom(Math.max(1, Number((lbScale - 0.35).toFixed(2)))));
  if (lightbox) {
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox || e.target.id === 'lbStage') closeLb();
    });
  }
  window.addEventListener('keydown', (e) => {
    if (!lightbox || !lightbox.classList.contains('is-open')) return;
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowRight') openLb(lbIdx + 1);
    if (e.key === 'ArrowLeft') openLb(lbIdx - 1);
  });
})();
