document.addEventListener('DOMContentLoaded', () => {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* ----------------------------------------------------------------------
       1. Light & Dark Theme Switcher
       ---------------------------------------------------------------------- */
    const themeToggle = document.getElementById('themeToggle');
    const themeLabel = document.getElementById('themeLabel');
    const metaThemeColor = document.querySelector('meta[name="theme-color"]');

    function applyTheme(theme, persist = false) {
        document.documentElement.setAttribute('data-theme', theme);
        const isDark = theme === 'dark';

        if (themeToggle) {
            themeToggle.setAttribute('aria-label', isDark ? 'Ubah ke mode terang' : 'Ubah ke mode gelap');
            themeToggle.setAttribute('aria-pressed', String(isDark));
        }
        if (themeLabel) {
            themeLabel.textContent = isDark ? 'Terang' : 'Gelap';
        }
        if (metaThemeColor) {
            metaThemeColor.setAttribute('content', isDark ? '#090D12' : '#FFFFFF');
        }
        if (persist) {
            try {
                localStorage.setItem('mdta-theme', theme);
            } catch (e) {}
        }
    }

    applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light', false);

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const current = document.documentElement.getAttribute('data-theme');
            themeToggle.classList.add('is-switching');
            applyTheme(current === 'dark' ? 'light' : 'dark', true);
            window.setTimeout(() => themeToggle.classList.remove('is-switching'), 420);
        });
    }

    /* ----------------------------------------------------------------------
       2. Scroll Progress, Sticky Header & Back-to-Top
       ---------------------------------------------------------------------- */
    const scrollProgress = document.getElementById('scrollProgress');
    const siteHeader = document.getElementById('siteHeader');
    const backToTop = document.getElementById('backToTop');
    const bgCanvas = document.querySelector('.bg-ambient-canvas');

    let ticking = false;
    function onScroll() {
        if (ticking) return;
        ticking = true;
        window.requestAnimationFrame(() => {
            const scrollTop = window.scrollY || document.documentElement.scrollTop;
            const docHeight = document.documentElement.scrollHeight - window.innerHeight;

            if (scrollProgress && docHeight > 0) {
                scrollProgress.style.width = `${Math.min(100, Math.max(0, (scrollTop / docHeight) * 100))}%`;
            }
            if (siteHeader) {
                siteHeader.classList.toggle('scrolled', scrollTop > 16);
            }
            if (backToTop) {
                backToTop.classList.toggle('visible', scrollTop > 360);
            }
            if (bgCanvas && !prefersReducedMotion) {
                const shift = Math.min(60, scrollTop * 0.04);
                bgCanvas.style.transform = `translate3d(0, ${-shift}px, 0)`;
            }
            ticking = false;
        });
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    if (backToTop) {
        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: prefersReducedMotion ? 'auto' : 'smooth' });
        });
    }

    /* ----------------------------------------------------------------------
       3. Scroll-Triggered Reveal Animations
       ---------------------------------------------------------------------- */
    const animatedEls = document.querySelectorAll('[data-animate]');
    if (animatedEls.length > 0) {
        if (prefersReducedMotion || !('IntersectionObserver' in window)) {
            animatedEls.forEach(el => el.classList.add('is-visible'));
        } else {
            const observer = new IntersectionObserver((entries, obs) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        obs.unobserve(entry.target);
                    }
                });
            }, {
                threshold: 0.02,
                rootMargin: '0px 0px 60px 0px'
            });

            animatedEls.forEach(el => {
                const rect = el.getBoundingClientRect();
                if (rect.top < window.innerHeight + 40) {
                    el.classList.add('is-visible');
                } else {
                    observer.observe(el);
                }
            });
        }
    }

    /* ----------------------------------------------------------------------
       3b. Smooth Count-Up Animation for Key Numbers
       ---------------------------------------------------------------------- */
    const countEls = document.querySelectorAll('[data-count-to]');
    if (countEls.length > 0 && !prefersReducedMotion) {
        function animateCount(el) {
            if (el.dataset.counted === 'true') return;
            el.dataset.counted = 'true';

            const target = parseInt(el.getAttribute('data-count-to'), 10);
            const start = parseInt(el.getAttribute('data-count-from') || '0', 10);
            if (Number.isNaN(target)) return;

            const duration = 900;
            const startTime = performance.now();

            function step(now) {
                const progress = Math.min(1, (now - startTime) / duration);
                const eased = 1 - Math.pow(1 - progress, 3);
                const currentVal = Math.round(start + (target - start) * eased);
                el.textContent = String(currentVal);
                if (progress < 1) {
                    window.requestAnimationFrame(step);
                } else {
                    el.textContent = String(target);
                }
            }

            window.requestAnimationFrame(step);
        }

        if ('IntersectionObserver' in window) {
            const countObserver = new IntersectionObserver((entries, obs) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        animateCount(entry.target);
                        obs.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.2 });

            countEls.forEach(el => countObserver.observe(el));
        } else {
            countEls.forEach(animateCount);
        }
    }

    /* ----------------------------------------------------------------------
       4. Hero Showcase Carousel (Progress Bar, Arrows & Touch Swipe)
       ---------------------------------------------------------------------- */
    const showcase = document.getElementById('heroSlideshow');
    const slides = showcase ? Array.from(showcase.querySelectorAll('.showcase-slide')) : [];
    const heroCounter = document.getElementById('heroCounter');
    const heroCaption = document.getElementById('heroCaption');
    const heroPrev = document.getElementById('heroPrev');
    const heroNext = document.getElementById('heroNext');
    const progressBar = document.getElementById('heroProgressBar');

    if (slides.length > 0) {
        let currentIndex = 0;
        let timer = null;
        let touchStartX = 0;
        const INTERVAL_MS = 5500;
        const totalStr = String(slides.length).padStart(2, '0');

        function restartProgress() {
            if (!progressBar || prefersReducedMotion) return;
            progressBar.classList.remove('running');
            void progressBar.offsetWidth;
            progressBar.classList.add('running');
        }

        function goTo(idx) {
            slides[currentIndex].classList.remove('active');
            currentIndex = (idx + slides.length) % slides.length;
            const activeSlide = slides[currentIndex];
            activeSlide.classList.add('active');

            if (heroCounter) {
                heroCounter.textContent = `${String(currentIndex + 1).padStart(2, '0')} / ${totalStr}`;
            }
            if (heroCaption) {
                heroCaption.textContent = activeSlide.getAttribute('data-caption') || '';
            }
            restartProgress();
        }

        function startAutoplay() {
            if (slides.length <= 1) return;
            stopAutoplay();
            restartProgress();
            timer = window.setInterval(() => goTo(currentIndex + 1), INTERVAL_MS);
        }

        function stopAutoplay() {
            if (timer) {
                window.clearInterval(timer);
                timer = null;
            }
        }

        if (heroPrev) {
            heroPrev.addEventListener('click', () => {
                goTo(currentIndex - 1);
                startAutoplay();
            });
        }
        if (heroNext) {
            heroNext.addEventListener('click', () => {
                goTo(currentIndex + 1);
                startAutoplay();
            });
        }

        showcase.addEventListener('touchstart', (e) => {
            touchStartX = e.changedTouches[0].screenX;
        }, { passive: true });

        showcase.addEventListener('touchend', (e) => {
            const dx = e.changedTouches[0].screenX - touchStartX;
            if (Math.abs(dx) > 40) {
                goTo(dx > 0 ? currentIndex - 1 : currentIndex + 1);
                startAutoplay();
            }
        }, { passive: true });

        document.addEventListener('visibilitychange', () => {
            if (document.hidden) stopAutoplay();
            else startAutoplay();
        });

        startAutoplay();
    }

    /* ----------------------------------------------------------------------
       5. Mobile Hamburger Menu
       ---------------------------------------------------------------------- */
    const hamburger = document.getElementById('hamburgerBtn');
    const navLinks = document.getElementById('navLinks');

    if (hamburger && navLinks) {
        function closeMenu() {
            navLinks.classList.remove('active');
            hamburger.classList.remove('is-open');
            hamburger.setAttribute('aria-expanded', 'false');
        }

        hamburger.addEventListener('click', (e) => {
            e.stopPropagation();
            const isOpen = navLinks.classList.toggle('active');
            hamburger.classList.toggle('is-open', isOpen);
            hamburger.setAttribute('aria-expanded', String(isOpen));
        });

        navLinks.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));

        document.addEventListener('click', (e) => {
            if (navLinks.classList.contains('active') && !navLinks.contains(e.target) && !hamburger.contains(e.target)) {
                closeMenu();
            }
        });

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && navLinks.classList.contains('active')) {
                closeMenu();
                hamburger.focus();
            }
        });
    }

    /* ----------------------------------------------------------------------
       6. Gallery Filter Tabs & Global Lightbox (with Touch Swipe)
       ---------------------------------------------------------------------- */
    const filterBtns = document.querySelectorAll('.filter-btn');
    const galleryCount = document.getElementById('galleryCount');
    const lightboxTriggers = Array.from(document.querySelectorAll('[data-lightbox-src]'));

    if (filterBtns.length > 0 && lightboxTriggers.length > 0) {
        filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                const filter = btn.getAttribute('data-filter');
                filterBtns.forEach(b => {
                    const active = b === btn;
                    b.classList.toggle('active', active);
                    b.setAttribute('aria-selected', String(active));
                });

                let count = 0;
                lightboxTriggers.forEach(item => {
                    const cat = item.getAttribute('data-category');
                    const visible = filter === 'all' || cat === filter;
                    item.classList.toggle('is-hidden', !visible);
                    item.classList.remove('filter-enter');
                    if (visible) {
                        item.classList.add('is-visible');
                        item.style.animationDelay = `${Math.min(count, 8) * 35}ms`;
                        void item.offsetWidth;
                        item.classList.add('filter-enter');
                        count++;
                    }
                });

                if (galleryCount) {
                    galleryCount.innerHTML = `Menampilkan <strong>${count}</strong> foto`;
                }
            });
        });
    }

    const lightbox = document.getElementById('galleryLightbox');
    if (lightbox && lightboxTriggers.length > 0) {
        const lightboxImg = document.getElementById('lightboxImg');
        const lightboxCaption = document.getElementById('lightboxCaption');
        const lightboxCounter = document.getElementById('lightboxCounter');
        const btnClose = document.getElementById('lightboxClose');
        const btnPrev = document.getElementById('lightboxPrev');
        const btnNext = document.getElementById('lightboxNext');

        let visibleItems = [];
        let activeIdx = 0;
        let lastFocused = null;
        let touchStartX = 0;

        function render(idx) {
            if (visibleItems.length === 0) return;
            activeIdx = (idx + visibleItems.length) % visibleItems.length;
            const item = visibleItems[activeIdx];
            const src = item.getAttribute('data-lightbox-src');
            const caption = item.getAttribute('data-lightbox-caption') || '';

            lightboxImg.src = src;
            lightboxImg.alt = caption;
            lightboxCaption.textContent = caption;
            lightboxCounter.textContent = visibleItems.length > 1 ? `${activeIdx + 1} / ${visibleItems.length}` : '';

            const showNav = visibleItems.length > 1;
            if (btnPrev) btnPrev.style.display = showNav ? '' : 'none';
            if (btnNext) btnNext.style.display = showNav ? '' : 'none';
        }

        function open(clicked) {
            visibleItems = lightboxTriggers.filter(el => !el.classList.contains('is-hidden'));
            const idx = visibleItems.indexOf(clicked);
            if (idx === -1) return;

            lastFocused = document.activeElement;
            render(idx);
            lightbox.hidden = false;
            document.body.style.overflow = 'hidden';
            if (btnClose) btnClose.focus();
        }

        function close() {
            lightbox.hidden = true;
            document.body.style.overflow = '';
            if (lastFocused && typeof lastFocused.focus === 'function') {
                lastFocused.focus();
            }
        }

        lightboxTriggers.forEach(item => item.addEventListener('click', () => open(item)));
        if (btnClose) btnClose.addEventListener('click', close);
        if (btnPrev) btnPrev.addEventListener('click', () => render(activeIdx - 1));
        if (btnNext) btnNext.addEventListener('click', () => render(activeIdx + 1));
        lightbox.querySelectorAll('[data-lightbox-close]').forEach(el => el.addEventListener('click', close));

        lightbox.addEventListener('touchstart', (e) => {
            touchStartX = e.changedTouches[0].screenX;
        }, { passive: true });

        lightbox.addEventListener('touchend', (e) => {
            const dx = e.changedTouches[0].screenX - touchStartX;
            if (Math.abs(dx) > 45 && visibleItems.length > 1) {
                render(dx > 0 ? activeIdx - 1 : activeIdx + 1);
            }
        }, { passive: true });

        document.addEventListener('keydown', (e) => {
            if (lightbox.hidden) return;
            if (e.key === 'Escape') close();
            if (e.key === 'ArrowLeft' && visibleItems.length > 1) render(activeIdx - 1);
            if (e.key === 'ArrowRight' && visibleItems.length > 1) render(activeIdx + 1);
        });
    }

    /* ----------------------------------------------------------------------
       7. Flash Alert Dismiss
       ---------------------------------------------------------------------- */
    document.querySelectorAll('.flash-alert').forEach(alert => {
        const closeBtn = alert.querySelector('.flash-close');
        if (closeBtn) closeBtn.addEventListener('click', () => alert.remove());
    });
});
