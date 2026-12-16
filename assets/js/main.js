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
