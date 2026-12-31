(() => {
  'use strict';

  /* ---------- Mobile Menu ---------- */
  const menuToggle = document.getElementById('menuToggle');
  const mobileNav = document.getElementById('mobileNav');
  if (menuToggle && mobileNav) {
    menuToggle.addEventListener('click', () => {
      const open = mobileNav.classList.toggle('is-open');
      menuToggle.setAttribute('aria-expanded', String(open));
    });
    mobileNav.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        mobileNav.classList.remove('is-open');
        menuToggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* ---------- Reveal on Scroll ---------- */
  const revealEls = document.querySelectorAll('.reveal');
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
      { threshold: 0.12 }
    );
    revealEls.forEach((el) => io.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('is-visible'));
  }

  /* ---------- Interactive 3D Studio ---------- */
  const VIEWERS = {
    exterior: {
      src: './viewer-exterior.html',
      title: 'Exterior Product 3D — Flushit v0.1 Enclosure & Pipe Mount',
      hint: 'Drag to orbit · Scroll to zoom · Right-drag to pan',
    },
    interior: {
      src: './viewer-interior.html',
      title: 'Internal Wiring 3D — ESP32, DRV8837, VL53L1X & Flow Sensor Map',
      hint: 'Click components · Filter rails · Orbit inside',
    },
  };

  const iframe = document.getElementById('studioIframe');
  const loader = document.getElementById('studioLoader');
  const launchBtn = document.getElementById('studioLaunchBtn');
  const titleEl = document.getElementById('studioTitle');
  const hintEl = document.getElementById('studioHint');
  const fullscreenLink = document.getElementById('studioFullscreen');
  const studioTabs = document.querySelectorAll('.studio-tab');

  let activeMode = 'exterior';
  let loadedMode = null;

  function loadViewer(mode) {
    const cfg = VIEWERS[mode];
    if (!cfg || !iframe) return;
    activeMode = mode;
    studioTabs.forEach((tab) => {
      const selected = tab.dataset.mode === mode;
      tab.classList.toggle('is-active', selected);
      tab.setAttribute('aria-selected', String(selected));
    });
    if (titleEl) titleEl.textContent = cfg.title;
    if (hintEl) hintEl.textContent = cfg.hint;
    if (fullscreenLink) fullscreenLink.href = cfg.src;

    if (loadedMode !== mode) {
      iframe.src = cfg.src;
      loadedMode = mode;
      if (loader) loader.classList.add('is-hidden');
    }
  }

  studioTabs.forEach((tab) => {
    tab.addEventListener('click', () => loadViewer(tab.dataset.mode));
  });

  if (launchBtn) {
    launchBtn.addEventListener('click', () => loadViewer(activeMode));
  }

  // Lazy-load the 3D scene smoothly once the studio band approaches the viewport.
  const studioSection = document.getElementById('studio');
  if (studioSection && 'IntersectionObserver' in window) {
    const studioIO = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting) && !loadedMode) {
          loadViewer('exterior');
          studioIO.disconnect();
        }
      },
      { rootMargin: '240px 0px' }
    );
    studioIO.observe(studioSection);
  }

  /* ---------- Exploded Architecture Hotspots ---------- */
  const HOTSPOTS = {
    sensor: {
      label: 'Module 01 · Sensing',
      title: 'VL53L1X Time-of-Flight Sensor',
      desc: 'Measures user distance with a laser ToF beam through the dark front lens window. Uses a 2 s dwell filter so walk-bys do not trigger accidental flushes.',
      spec: 'Bus: Shared I2C (0x29)\nPins: SDA D21 · SCL D22 · 3V3 · GND\nRange: up to 4 m',
    },
    pcb: {
      label: 'Module 01 · Control',
      title: 'ESP32 Type-C + DRV8837 Driver',
      desc: 'Coordinates presence filtering, OLED status, manual override, flow pulse counting, and reversing ±6V pulses into the latching valve coil.',
      spec: 'Board: ESP32 Type-C (30-pin, 3.3V logic)\nDriver: TI DRV8837 H-bridge (1.8–11V, 3A peak)\nControl: IN1 D25 · IN2 D26 · nSLEEP D27 (10 kΩ PD)',
    },
    battery: {
      label: 'Module 01 · Power',
      title: '4× AA Pack + 4700 µF Buffer Cap',
      desc: 'Runs the entire unit without AC mains wiring. A 4700 µF 25V capacitor absorbs solenoid pulse spikes so the ESP32 never brown-outs.',
      spec: 'Supply: 4× AA (6.0–6.4V fresh) → VIN & VM\nDecoupling: 4700 µF 25V across +6V / GND\nRule: Unplug USB before feeding +6V to VIN',
    },
    seal: {
      label: 'Interface · Protection',
      title: 'O-Ring Gasket & Splash Seal',
      desc: 'Separates the dry electronics compartment from the wet plumbing body below, protecting the PCB and battery pack in humid washroom environments.',
      spec: 'Boundary: Dry enclosure above · Wet valve below\nCoupling: Removable service access',
    },
    coil: {
      label: 'Module 02 · Actuation',
      title: '½" 6V Bistable Latching Solenoid',
      desc: 'Unlike standard solenoids that draw current continuously to stay open, a latching valve holds its state magnetically with zero standby power.',
      spec: 'Open pulse: +6V for 45 ms\nClose pulse: −6V for 45 ms\nHolding current: 0 mA (DRV8837 sleep < 1 µA)',
    },
    strainer: {
      label: 'Module 02 · Plumbing',
      title: 'Brass Y-Strainer Valve Body',
      desc: 'Integrated stainless mesh traps pipe grit and scale before water enters the valve seat and inline ZJ-S201 flow sensor.',
      spec: 'Filter: Brass Y-strainer with mesh screen\nFlow check: ZJ-S201 Hall sensor inline after valve\nDivider: 10 kΩ / 10 kΩ → ESP32 D34 (3.3V safe)',
    },
  };

  const insLabel = document.getElementById('insLabel');
  const insTitle = document.getElementById('insTitle');
  const insDesc = document.getElementById('insDesc');
  const insSpec = document.getElementById('insSpec');
  const hotspotBtns = document.querySelectorAll('[data-hotspot]');

  function selectHotspot(key) {
    const data = HOTSPOTS[key];
    if (!data) return;
    if (insLabel) insLabel.textContent = data.label;
    if (insTitle) insTitle.textContent = data.title;
    if (insDesc) insDesc.textContent = data.desc;
    if (insSpec) insSpec.textContent = data.spec;
    hotspotBtns.forEach((btn) => {
      btn.classList.toggle('is-active', btn.dataset.hotspot === key);
    });
  }

  hotspotBtns.forEach((btn) => {
    btn.addEventListener('click', () => selectHotspot(btn.dataset.hotspot));
  });
  selectHotspot('sensor');

  /* ---------- Interactive Flush Cycle ---------- */
  const CYCLE_STEPS = [
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'SLEEP (< 1 µA)',
      coilClass: '',
      flow: '0 pulses',
      detail: 'Controller and DRV8837 rest in low-power sleep while the latching valve stays shut magnetically.',
      code: 'DRV8837 nSLEEP = LOW',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'IDLE (0 mA)',
      coilClass: '',
      flow: '0 pulses',
      detail: 'VL53L1X Time-of-Flight sensor detects a person standing inside the configured urinal zone.',
      code: 'VL53L1X (0x29) · in range',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'IDLE (0 mA)',
      coilClass: '',
      flow: '0 pulses',
      detail: 'A 2 s dwell timer filters out people merely walking past the urinal, preventing false flushes.',
      code: 'dwell >= 2000 ms',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: 'ARMING',
      coilClass: 'is-pulse',
      flow: '0 pulses',
      detail: 'User clears the sensor zone. Controller confirms presence lasted past the dwell threshold.',
      code: 'state → TRIGGER_FLUSH',
    },
    {
      valve: 'OPEN',
      valveClass: 'is-open',
      coil: '+6V · 45 ms',
      coilClass: 'is-pulse',
      flow: 'Starting…',
      detail: 'DRV8837 wakes and fires a single 45 ms forward pulse to latch the valve open. LED D18 turns on.',
      code: 'IN1=HIGH IN2=LOW (45 ms)',
    },
    {
      valve: 'OPEN',
      valveClass: 'is-open',
      coil: 'LATCHED (0 mA)',
      coilClass: '',
      flow: 'Counting (D34)',
      detail: 'Water flows inline through the ZJ-S201 sensor (10 kΩ / 10 kΩ divider keeps signal at 3.3V safe level).',
      code: 'ZJ-S201 → D34 pulses',
    },
    {
      valve: 'CLOSED',
      valveClass: '',
      coil: '−6V · 45 ms',
      coilClass: 'is-pulse',
      flow: 'Verified',
      detail: 'After the flush timer completes, DRV8837 reverses polarity for 45 ms to latch the valve shut and returns to sleep.',
      code: 'IN1=LOW IN2=HIGH (45 ms)',
    },
  ];

  const cycleSteps = document.querySelectorAll('.cycle-step');
  const telValve = document.getElementById('telValve');
  const telCoil = document.getElementById('telCoil');
  const telFlow = document.getElementById('telFlow');
  const cycleDetailText = document.getElementById('cycleDetailText');
  const cycleDetailCode = document.getElementById('cycleDetailCode');
  const playCycleBtn = document.getElementById('playCycleBtn');

  let currentStep = 0;
  let playTimer = null;

  function setCycleStep(idx) {
    currentStep = idx;
    const step = CYCLE_STEPS[idx];
    if (!step) return;
    cycleSteps.forEach((el, i) => el.classList.toggle('is-active', i === idx));
    if (telValve) {
      telValve.textContent = step.valve;
      telValve.className = step.valveClass;
    }
    if (telCoil) {
      telCoil.textContent = step.coil;
      telCoil.className = step.coilClass;
    }
    if (telFlow) telFlow.textContent = step.flow;
    if (cycleDetailText) cycleDetailText.textContent = step.detail;
    if (cycleDetailCode) cycleDetailCode.textContent = step.code;
  }

  function stopCycle() {
    if (playTimer !== null) {
      window.clearInterval(playTimer);
      playTimer = null;
    }
    if (playCycleBtn) playCycleBtn.textContent = 'Play Flush Cycle';
  }

  cycleSteps.forEach((el, idx) => {
    el.addEventListener('click', () => {
      stopCycle();
      setCycleStep(idx);
    });
  });

  if (playCycleBtn) {
    playCycleBtn.addEventListener('click', () => {
      if (playTimer !== null) {
        stopCycle();
        return;
      }
      playCycleBtn.textContent = 'Pause Cycle';
      setCycleStep((currentStep + 1) % CYCLE_STEPS.length);
      playTimer = window.setInterval(() => {
        setCycleStep((currentStep + 1) % CYCLE_STEPS.length);
      }, 1500);
    });
  }
  setCycleStep(0);

  /* ---------- Full-HD Lightbox with Zoom ---------- */
  const GALLERY = [
    {
      src: './assets/cover_hero_urinal.jpg',
      title: 'Flushit v0.1 — Mounted Concept Render',
      meta: '1152 × 864 · Exterior retrofit unit',
    },
    {
      src: './assets/two_module_exploded.jpg',
      title: 'Two-Module Exploded Architecture',
      meta: '1152 × 864 · Dry electronics + brass valve body',
    },
    {
      src: './assets/bucket_test_rig.jpg',
      title: 'Gravity-Fed Bench Test Rig',
      meta: '1152 × 864 · Prototype validation layout',
    },
    {
      src: './assets/circuit-2d.png',
      title: 'Zero-Confusion 2D Circuit Blueprint',
      meta: '2200 × 1560 · Full wiring & pin map',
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

  let lbIndex = 0;
  let lbScale = 1;

  function applyZoom() {
    if (lbImg) lbImg.style.transform = `scale(${lbScale})`;
  }

  function openLightbox(index) {
    lbIndex = ((index % GALLERY.length) + GALLERY.length) % GALLERY.length;
    const item = GALLERY[lbIndex];
    if (!item || !lightbox || !lbImg) return;
    lbScale = 1;
    applyZoom();
    lbImg.src = item.src;
    lbImg.alt = item.title;
    if (lbTitle) lbTitle.textContent = item.title;
    if (lbMeta) lbMeta.textContent = item.meta;
    if (lbDownload) lbDownload.href = item.src;
    lightbox.classList.add('is-open');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    if (!lightbox) return;
    lightbox.classList.remove('is-open');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('[data-lightbox]').forEach((el) => {
    el.addEventListener('click', () => openLightbox(Number(el.dataset.lightbox)));
  });

  if (lbClose) lbClose.addEventListener('click', closeLightbox);
  if (lbPrev) lbPrev.addEventListener('click', () => openLightbox(lbIndex - 1));
  if (lbNext) lbNext.addEventListener('click', () => openLightbox(lbIndex + 1));
  if (lbZoomIn) {
    lbZoomIn.addEventListener('click', () => {
      lbScale = Math.min(2.6, Number((lbScale + 0.35).toFixed(2)));
      applyZoom();
    });
  }
  if (lbZoomOut) {
    lbZoomOut.addEventListener('click', () => {
      lbScale = Math.max(1, Number((lbScale - 0.35).toFixed(2)));
      applyZoom();
    });
  }
  if (lightbox) {
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox || e.target.id === 'lbStage') closeLightbox();
    });
  }
  window.addEventListener('keydown', (e) => {
    if (!lightbox || !lightbox.classList.contains('is-open')) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowRight') openLightbox(lbIndex + 1);
    if (e.key === 'ArrowLeft') openLightbox(lbIndex - 1);
  });
})();
