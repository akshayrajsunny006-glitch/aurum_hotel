/* ============================================================
   AURUM HOTEL - Luxury JS Enhancements
   ============================================================ */

(function () {
  'use strict';

  /* ── HEADER SCROLL ─────────────────────────────────────── */
  var header = document.querySelector('.site-header');
  if (header) {
    window.addEventListener('scroll', function () {
      header.classList.toggle('scrolled', window.scrollY > 40);
    }, { passive: true });
  }

  /* ── MOBILE NAV ────────────────────────────────────────── */
  var toggle  = document.querySelector('.nav__toggle');
  var mobileNav = document.querySelector('.mobile-nav');
  var closeBtn  = document.querySelector('.mobile-nav__close');

  if (toggle && mobileNav) {
    toggle.addEventListener('click', function () {
      mobileNav.classList.add('open');
      document.body.style.overflow = 'hidden';
    });
  }

  if (closeBtn && mobileNav) {
    closeBtn.addEventListener('click', function () {
      mobileNav.classList.remove('open');
      document.body.style.overflow = '';
    });
  }

  /* ── SCROLL REVEAL ─────────────────────────────────────── */
  var revealEls = document.querySelectorAll('[data-reveal]');
  if (revealEls.length && 'IntersectionObserver' in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    revealEls.forEach(function (el, i) {
      el.style.transitionDelay = (i % 4) * 0.1 + 's';
      observer.observe(el);
    });
  } else {
    revealEls.forEach(function (el) { el.classList.add('revealed'); });
  }

  /* ── BOOKING BAR DATES ─────────────────────────────────── */
  var checkinInput  = document.getElementById('checkin');
  var checkoutInput = document.getElementById('checkout');

  if (checkinInput) {
    var today = new Date().toISOString().split('T')[0];
    checkinInput.setAttribute('min', today);
    if (!checkinInput.value) checkinInput.value = today;

    checkinInput.addEventListener('change', function () {
      if (checkoutInput) {
        checkoutInput.setAttribute('min', this.value);
        if (checkoutInput.value && checkoutInput.value <= this.value) {
          var next = new Date(this.value);
          next.setDate(next.getDate() + 1);
          checkoutInput.value = next.toISOString().split('T')[0];
        }
      }
    });
  }

  /* ── PRICE CALCULATOR (booking form) ───────────────────── */
  function recalcPrice() {
    var cIn  = document.getElementById('checkin');
    var cOut = document.getElementById('checkout');
    var rateEl = document.getElementById('room-rate');
    var totalEl = document.getElementById('total-price');
    var nightsEl = document.getElementById('nights-count');
    var nightsRowEl = document.getElementById('nights-row');

    if (!cIn || !cOut || !rateEl) return;

    var d1 = new Date(cIn.value);
    var d2 = new Date(cOut.value);
    var diff = Math.round((d2 - d1) / 86400000);

    if (diff > 0) {
      var rate = parseFloat(rateEl.dataset.rate || 0);
      var total = rate * diff;
      if (nightsEl) nightsEl.textContent = diff;
      if (nightsRowEl) nightsRowEl.style.display = '';
      if (totalEl) totalEl.textContent = total.toLocaleString('en-IN', { maximumFractionDigits: 0 });
    }
  }

  ['checkin', 'checkout'].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.addEventListener('change', recalcPrice);
  });

  recalcPrice();

  /* ── FORM FLOATING LABELS ──────────────────────────────── */
  document.querySelectorAll('.form-control').forEach(function (input) {
    function update() {
      input.classList.toggle('has-value', input.value.trim() !== '');
    }
    input.addEventListener('input', update);
    input.addEventListener('change', update);
    update();
  });

  /* ── SMOOTH DISMISS ALERTS ─────────────────────────────── */
  document.querySelectorAll('[data-dismiss]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = btn.closest('[data-dismissible]');
      if (target) {
        target.style.transition = 'opacity 0.3s';
        target.style.opacity = '0';
        setTimeout(function () { target.remove(); }, 300);
      }
    });
  });

  /* ── TABLE ROW LINKS ───────────────────────────────────── */
  document.querySelectorAll('tr[data-href]').forEach(function (row) {
    row.style.cursor = 'pointer';
    row.addEventListener('click', function () {
      window.location.href = row.dataset.href;
    });
  });

  /* ── CONFIRM DIALOG ────────────────────────────────────── */
  document.querySelectorAll('[data-confirm]').forEach(function (el) {
    el.addEventListener('click', function (e) {
      var msg = el.dataset.confirm || 'Are you sure?';
      if (!window.confirm(msg)) { e.preventDefault(); }
    });
  });

})();
