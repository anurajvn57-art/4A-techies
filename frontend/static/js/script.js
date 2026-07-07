/* =========================================================
   COLLEGE PLACEMENT PREDICTION SYSTEM — SCRIPT
   ========================================================= */

document.addEventListener('DOMContentLoaded', () => {

    /* ---------- Footer year ---------- */
    const yearEl = document.getElementById('year');
    if (yearEl) {
        yearEl.textContent = new Date().getFullYear();
    }

    /* ---------- Sticky navbar shadow on scroll ---------- */
    const navbar = document.getElementById('navbar');
    if (navbar) {
        const toggleNavShadow = () => {
            if (window.scrollY > 8) {
                navbar.classList.add('is-scrolled');
            } else {
                navbar.classList.remove('is-scrolled');
            }
        };
        toggleNavShadow();
        window.addEventListener('scroll', toggleNavShadow, { passive: true });
    }

    /* ---------- Mobile hamburger menu ---------- */
    const navToggle = document.getElementById('navToggle');
    const navLinks = document.getElementById('navLinks');

    if (navToggle && navLinks) {
        navToggle.addEventListener('click', () => {
            const isOpen = navLinks.classList.toggle('is-open');
            navToggle.classList.toggle('is-open', isOpen);
            navToggle.setAttribute('aria-expanded', String(isOpen));
        });

        // Close the mobile menu when a link is tapped
        navLinks.querySelectorAll('.nav-link').forEach((link) => {
            link.addEventListener('click', () => {
                navLinks.classList.remove('is-open');
                navToggle.classList.remove('is-open');
                navToggle.setAttribute('aria-expanded', 'false');
            });
        });
    }

    /* ---------- Fade-in sections on scroll ---------- */
    const fadeEls = document.querySelectorAll('.fade-in');

    if ('IntersectionObserver' in window && fadeEls.length) {
        const observer = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
        );

        fadeEls.forEach((el) => observer.observe(el));
    } else {
        // Fallback: reveal everything immediately if unsupported
        fadeEls.forEach((el) => el.classList.add('is-visible'));
    }

    /* ---------- Prediction form: lightweight client-side validation ---------- */
    const predictionForm = document.getElementById('predictionForm');

    if (predictionForm) {
        predictionForm.addEventListener('submit', (event) => {
            const requiredFields = predictionForm.querySelectorAll('[required]');
            let hasError = false;

            requiredFields.forEach((field) => {
                field.classList.remove('field-invalid');
                if (!field.value.trim()) {
                    field.classList.add('field-invalid');
                    hasError = true;
                }
            });

            if (hasError) {
                event.preventDefault();
            }
        });

        // Clear the invalid state as soon as the user starts fixing a field
        predictionForm.querySelectorAll('input, select').forEach((field) => {
            field.addEventListener('input', () => field.classList.remove('field-invalid'));
        });
    }

});