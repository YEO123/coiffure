/* Mel braids — interactivité légère */
(function () {
  'use strict';

  // ---- Année dans le footer ----
  const yearEl = document.getElementById('year');
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  // ---- Menu mobile ----
  const toggle = document.querySelector('.nav-toggle');
  const nav = document.querySelector('.nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.querySelectorAll('a').forEach(a => {
      a.addEventListener('click', () => {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  // ---- Reveal on scroll ----
  const revealEls = document.querySelectorAll(
    '.section-head, .service-card, .price-card, .testimonial, .about-text, .about-media, .gallery-item, .contact-form, .contact-info'
  );
  revealEls.forEach(el => el.classList.add('reveal'));

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, { threshold: 0.12 });
    revealEls.forEach(el => io.observe(el));
  } else {
    revealEls.forEach(el => el.classList.add('in'));
  }

  // ---- Lightbox galerie ----
  const galleryItems = Array.from(document.querySelectorAll('.gallery-item'));
  const lightbox = document.getElementById('lightbox');
  const lbImg = document.getElementById('lightboxImg');
  const lbCap = document.getElementById('lightboxCap');
  const lbClose = document.querySelector('.lightbox-close');
  const lbPrev = document.querySelector('.lightbox-prev');
  const lbNext = document.querySelector('.lightbox-next');
  let lbIndex = 0;

  function openLightbox(index) {
    lbIndex = index;
    const item = galleryItems[lbIndex];
    const img = item.querySelector('img');
    const cap = item.querySelector('figcaption');
    lbImg.src = img.src;
    lbImg.alt = img.alt;
    lbCap.textContent = cap ? cap.textContent : '';
    lightbox.classList.add('is-open');
    lightbox.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.classList.remove('is-open');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function step(delta) {
    lbIndex = (lbIndex + delta + galleryItems.length) % galleryItems.length;
    openLightbox(lbIndex);
  }

  galleryItems.forEach((item, i) => {
    item.addEventListener('click', () => openLightbox(i));
  });
  if (lbClose) lbClose.addEventListener('click', closeLightbox);
  if (lbPrev) lbPrev.addEventListener('click', () => step(-1));
  if (lbNext) lbNext.addEventListener('click', () => step(1));
  if (lightbox) {
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox) closeLightbox();
    });
  }
  document.addEventListener('keydown', (e) => {
    if (!lightbox.classList.contains('is-open')) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') step(-1);
    if (e.key === 'ArrowRight') step(1);
  });

  // ---- Formulaire de contact ----
  window.melBraids = {
    handleForm(event) {
      event.preventDefault();
      const form = event.target;
      const data = new FormData(form);
      const note = document.getElementById('formNote');

      const name = (data.get('name') || '').toString().trim();
      const phone = (data.get('phone') || '').toString().trim();
      const service = (data.get('service') || '').toString().trim();
      const date = (data.get('date') || '').toString().trim();
      const message = (data.get('message') || '').toString().trim();

      const lines = [
        'Bonjour Mel ! Je souhaite réserver :',
        `• Nom : ${name}`,
        `• Téléphone : ${phone}`,
        `• Coiffure : ${service}`,
      ];
      if (date) lines.push(`• Date souhaitée : ${date}`);
      if (message) lines.push(`• Message : ${message}`);

      const text = encodeURIComponent(lines.join('\n'));
      const waUrl = `https://wa.me/33612125222?text=${text}`;

      if (note) {
        note.textContent = 'Ouverture de WhatsApp pour finaliser votre demande…';
      }
      window.open(waUrl, '_blank', 'noopener');
      return false;
    }
  };
})();
