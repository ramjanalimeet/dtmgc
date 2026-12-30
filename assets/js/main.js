(() => {
  const header = document.getElementById('header');
  const bar = document.getElementById('mobileBar');
  const nav = document.getElementById('nav');
  const toggle = document.querySelector('.menu-toggle');

  // Header shadow and mobile sticky CTA once the hero has scrolled away
  const onScroll = () => {
    const y = window.scrollY;
    header.classList.toggle('scrolled', y > 8);
    bar && bar.classList.toggle('show', y > window.innerHeight * 0.6);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // Mobile menu
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }));

  // Reveal on scroll
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(el => io.observe(el));
  } else {
    items.forEach(el => el.classList.add('in'));
  }

  // CTA click tracking hook: forwards to GA4 / GTM if the club adds one
  document.addEventListener('click', e => {
    const el = e.target.closest('[data-cta]');
    if (!el) return;
    const detail = { cta: el.dataset.cta, href: el.getAttribute('href') };
    if (window.gtag) window.gtag('event', 'cta_click', detail);
    if (window.dataLayer) window.dataLayer.push({ event: 'cta_click', ...detail });
  });

  const yr = document.getElementById('year');
  if (yr) yr.textContent = new Date().getFullYear();
})();

// Course hole explorer: tabs, prev/next, and click-to-load Vimeo flyovers
(() => {
  const root = document.querySelector('.hole-explorer');
  if (!root) return;
  const tabs = [...root.querySelectorAll('[role="tab"]')];
  const panels = [...root.querySelectorAll('[role="tabpanel"]')];

  const stopVideos = () => root.querySelectorAll('.hole-video iframe').forEach(f => {
    const box = f.parentElement; f.remove(); box.querySelector('.play').hidden = false;
  });

  const select = (i, focus) => {
    if (i < 0 || i >= tabs.length) return;
    stopVideos();
    tabs.forEach((t, j) => {
      const on = i === j;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      panels[j].hidden = !on;
    });
    if (focus) tabs[i].focus();
    history.replaceState(null, '', '#hole-' + (i + 1));
  };

  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(i));
    t.addEventListener('keydown', e => {
      const k = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
      if (k) { e.preventDefault(); select((i + k + tabs.length) % tabs.length, true); }
      if (e.key === 'Home') { e.preventDefault(); select(0, true); }
      if (e.key === 'End') { e.preventDefault(); select(tabs.length - 1, true); }
    });
  });

  root.addEventListener('click', e => {
    const step = e.target.closest('[data-step]');
    if (step) {
      const cur = tabs.findIndex(t => t.getAttribute('aria-selected') === 'true');
      select(cur + Number(step.dataset.step));
      return;
    }
    const play = e.target.closest('.play');
    if (play) {
      const box = play.parentElement;
      const f = document.createElement('iframe');
      f.src = box.dataset.src;
      f.title = box.dataset.title;
      f.allow = 'autoplay; fullscreen; picture-in-picture';
      f.allowFullscreen = true;
      play.hidden = true;
      box.appendChild(f);
    }
  });

  const fromHash = () => {
    const m = location.hash.match(/^#hole-(\d+)$/);
    if (m) {
      select(Number(m[1]) - 1);
      root.scrollIntoView();
    }
  };
  fromHash();
  window.addEventListener('hashchange', fromHash);
})();
