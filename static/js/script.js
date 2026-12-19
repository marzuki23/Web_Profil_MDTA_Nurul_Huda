document.addEventListener('DOMContentLoaded', () => {
    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    /* ----------------------------------------------------------------------
       0. Branded Page Preloader & Internal Navigation Loading Bar
       ---------------------------------------------------------------------- */
    const pageLoader = document.getElementById('pageLoader');
    const navTransitionBar = document.getElementById('navTransitionBar');

    if (pageLoader) {
        let loaderHidden = false;
        const hideLoader = () => {
            if (loaderHidden) return;
            loaderHidden = true;
            pageLoader.classList.add('is-done');
            window.setTimeout(() => {
                pageLoader.style.display = 'none';
            }, 480);
        };

        if (prefersReducedMotion) {
            hideLoader();
        } else {
            let hasVisited = false;
            try {
                hasVisited = sessionStorage.getItem('mdta-loaded-once') === '1';
                sessionStorage.setItem('mdta-loaded-once', '1');
            } catch (e) {}

            // Tampil elegan ±520ms di kunjungan awal, lebih singkat ±220ms saat pindah halaman
            const minDisplayMs = hasVisited ? 220 : 520;
            const startTs = performance.now();

            const scheduleHide = () => {
                const elapsed = performance.now() - startTs;
                const remaining = Math.max(0, minDisplayMs - elapsed);
                window.setTimeout(hideLoader, remaining);
            };

            if (document.readyState === 'complete') {
                scheduleHide();
            } else {
                window.addEventListener('load', scheduleHide, { once: true });
                // Fallback aman agar tidak pernah macet pada koneksi lambat
                window.setTimeout(hideLoader, 1800);
            }
        }
    }

    // Top loading bar halus saat klik tautan antar halaman internal
    if (navTransitionBar && !prefersReducedMotion) {
        document.querySelectorAll('a[href]').forEach(link => {
            link.addEventListener('click', (e) => {
                const href = link.getAttribute('href') || '';
                if (
                    !href ||
                    href.startsWith('#') ||
                    href.startsWith('mailto:') ||
                    href.startsWith('tel:') ||
                    link.target === '_blank' ||
                    e.metaKey || e.ctrlKey || e.shiftKey || e.altKey
                ) {
                    return;
                }
                if (href.startsWith('/')) {
                    navTransitionBar.classList.add('is-loading');
                }
            });
        });
    }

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
    const filterSelect = document.getElementById('galleryFilterSelect');
    const galleryCount = document.getElementById('galleryCount');
    const lightboxTriggers = Array.from(document.querySelectorAll('[data-lightbox-src]'));

    if ((filterBtns.length > 0 || filterSelect) && lightboxTriggers.length > 0) {
        function applyGalleryFilter(filter) {
            filterBtns.forEach(b => {
                const active = b.getAttribute('data-filter') === filter;
                b.classList.toggle('active', active);
                b.setAttribute('aria-selected', String(active));
            });

            if (filterSelect && filterSelect.value !== filter) {
                filterSelect.value = filter;
            }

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
        }

        filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                applyGalleryFilter(btn.getAttribute('data-filter'));
            });
        });

        if (filterSelect) {
            filterSelect.addEventListener('change', () => {
                applyGalleryFilter(filterSelect.value);
            });
        }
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

    /* ----------------------------------------------------------------------
       8. Floating Virtual Assistant Chatbot (Opsi 1 — Smart FAQ + WA Handoff)
       ---------------------------------------------------------------------- */
    const chatWidget = document.getElementById('chatbotWidget');
    const chatPanel = document.getElementById('chatbotPanel');
    const chatLauncher = document.getElementById('chatbotLauncher');
    const chatClose = document.getElementById('chatbotClose');
    const chatReset = document.getElementById('chatbotReset');
    const chatMessages = document.getElementById('chatbotMessages');
    const chatQuickReplies = document.getElementById('chatbotQuickReplies');
    const chatForm = document.getElementById('chatbotForm');
    const chatInput = document.getElementById('chatbotInput');

    if (chatWidget && chatPanel && chatLauncher && chatMessages) {
        const STORAGE_KEY = 'mdta-chat-history-v1';
        const INITIAL_CHIPS = ['Biaya PSDB', 'Syarat Daftar', 'Jadwal Belajar', 'Jumlah Santri', 'Program Unggulan', 'Alamat & Lokasi'];
        const WELCOME_MSG = {
            role: 'bot',
            text: 'Assalamu’alaikum! 👋\nSaya **Asisten Virtual MDTA Nurul Huda Muarareja**.\n\nSilakan pilih topik cepat di bawah atau ketik pertanyaan Anda seputar PSDB 2027/2028, biaya, jadwal belajar, maupun profil madrasah.',
            links: [],
            quick_replies: INITIAL_CHIPS
        };

        let history = [];
        let isBusy = false;

        function escapeHtml(str) {
            return String(str)
                .replace(/&/g, '&amp;')
                .replace(/</g, '&lt;')
                .replace(/>/g, '&gt;')
                .replace(/"/g, '&quot;');
        }

        function formatReply(text) {
            return escapeHtml(text)
                .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
                .replace(/\*(.+?)\*/g, '<em>$1</em>')
                .replace(/\n/g, '<br>');
        }

        function saveHistory() {
            try {
                sessionStorage.setItem(STORAGE_KEY, JSON.stringify(history.slice(-24)));
            } catch (e) {}
        }

        function loadHistory() {
            try {
                const raw = sessionStorage.getItem(STORAGE_KEY);
                if (raw) {
                    const parsed = JSON.parse(raw);
                    if (Array.isArray(parsed) && parsed.length > 0) return parsed;
                }
            } catch (e) {}
            return [WELCOME_MSG];
        }

        function renderQuickReplies(chips) {
            if (!chatQuickReplies) return;
            chatQuickReplies.innerHTML = '';
            (chips || []).forEach(label => {
                const btn = document.createElement('button');
                btn.type = 'button';
                btn.className = 'quick-chip';
                btn.textContent = label;
                btn.addEventListener('click', () => sendMessage(label));
                chatQuickReplies.appendChild(btn);
            });
        }

        function appendMessageEl(msg) {
            const wrapper = document.createElement('div');
            wrapper.className = `chat-msg ${msg.role === 'user' ? 'chat-msg-user' : 'chat-msg-bot'}`;

            const bubble = document.createElement('div');
            bubble.className = 'chat-bubble';
            bubble.innerHTML = msg.role === 'user' ? escapeHtml(msg.text) : formatReply(msg.text);
            wrapper.appendChild(bubble);

            if (msg.role === 'bot' && Array.isArray(msg.links) && msg.links.length > 0) {
                const linkGroup = document.createElement('div');
                linkGroup.className = 'chat-links';
                msg.links.forEach(item => {
                    const a = document.createElement('a');
                    a.className = `chat-link-btn${item.variant === 'whatsapp' ? ' is-whatsapp' : ''}`;
                    a.href = item.href;
                    a.textContent = item.label;
                    if (item.external) {
                        a.target = '_blank';
                        a.rel = 'noopener noreferrer';
                    }
                    linkGroup.appendChild(a);
                });
                wrapper.appendChild(linkGroup);
            }

            chatMessages.appendChild(wrapper);
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        function renderAll() {
            chatMessages.innerHTML = '';
            history.forEach(appendMessageEl);
            const lastBot = [...history].reverse().find(m => m.role === 'bot');
            renderQuickReplies((lastBot && lastBot.quick_replies) || INITIAL_CHIPS);
        }

        function setOpen(open) {
            chatWidget.classList.toggle('is-open', open);
            chatPanel.hidden = !open;
            chatPanel.setAttribute('aria-hidden', String(!open));
            chatLauncher.setAttribute('aria-expanded', String(open));
            if (open) {
                chatMessages.scrollTop = chatMessages.scrollHeight;
                if (chatInput && window.innerWidth > 640) {
                    chatInput.focus();
                }
            }
        }

        async function sendMessage(text) {
            const clean = (text || '').trim();
            if (!clean || isBusy) return;
            isBusy = true;

            const userMsg = { role: 'user', text: clean };
            history.push(userMsg);
            appendMessageEl(userMsg);
            saveHistory();

            if (chatInput) chatInput.value = '';

            // Typing indicator
            const typingEl = document.createElement('div');
            typingEl.className = 'chat-msg chat-msg-bot';
            typingEl.innerHTML = '<div class="chat-bubble chat-typing" aria-label="Mengetik"><span></span><span></span><span></span></div>';
            chatMessages.appendChild(typingEl);
            chatMessages.scrollTop = chatMessages.scrollHeight;

            try {
                const [res] = await Promise.all([
                    fetch('/api/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message: clean })
                    }),
                    new Promise(r => window.setTimeout(r, 280))
                ]);

                const data = await res.json();
                typingEl.remove();

                const botMsg = {
                    role: 'bot',
                    text: data.reply || 'Maaf, terjadi kendala saat memproses pertanyaan Anda.',
                    links: data.links || [],
                    quick_replies: data.quick_replies || INITIAL_CHIPS
                };
                history.push(botMsg);
                appendMessageEl(botMsg);
                renderQuickReplies(botMsg.quick_replies);
                saveHistory();
            } catch (err) {
                typingEl.remove();
                const errMsg = {
                    role: 'bot',
                    text: 'Maaf, koneksi sedang terkendala. Silakan coba lagi atau hubungi panitia melalui halaman Kontak.',
                    links: [{ label: 'Buka Halaman Kontak', href: '/contact', external: false }],
                    quick_replies: INITIAL_CHIPS
                };
                history.push(errMsg);
                appendMessageEl(errMsg);
                renderQuickReplies(INITIAL_CHIPS);
            } finally {
                isBusy = false;
            }
        }

        history = loadHistory();
        renderAll();

        chatLauncher.addEventListener('click', () => setOpen(chatPanel.hidden));
        if (chatClose) chatClose.addEventListener('click', () => setOpen(false));
        if (chatReset) {
            chatReset.addEventListener('click', () => {
                history = [WELCOME_MSG];
                saveHistory();
                renderAll();
            });
        }

        if (chatForm) {
            chatForm.addEventListener('submit', (e) => {
                e.preventDefault();
                sendMessage(chatInput ? chatInput.value : '');
            });
        }

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && !chatPanel.hidden) {
                setOpen(false);
                chatLauncher.focus();
            }
        });
    }

    /* ----------------------------------------------------------------------
       9. Tanggal Hijriah Otomatis (Tanpa API)
       ---------------------------------------------------------------------- */
    const hijriEls = document.querySelectorAll('[data-hijri-date]');
    if (hijriEls.length > 0 && typeof Intl !== 'undefined' && Intl.DateTimeFormat) {
        let formattedHijri = '';
        const now = new Date();
        for (const locale of ['id-ID-u-ca-islamic-umalqura', 'id-ID-u-ca-islamic']) {
            try {
                const str = new Intl.DateTimeFormat(locale, {
                    day: 'numeric',
                    month: 'long',
                    year: 'numeric'
                }).format(now);
                if (str) {
                    formattedHijri = str.replace(/AH$/i, 'H').replace(/H?$/, (m) => (str.includes('H') ? '' : ' H'));
                    break;
                }
            } catch (e) {}
        }
        if (formattedHijri) {
            hijriEls.forEach(el => {
                el.textContent = formattedHijri;
            });
        }
    }

    /* ----------------------------------------------------------------------
       10. PSDB FAQ Accordion
       ---------------------------------------------------------------------- */
    const faqItems = document.querySelectorAll('#psdbFaq .faq-item');
    if (faqItems.length > 0) {
        faqItems.forEach(item => {
            const btn = item.querySelector('.faq-trigger');
            if (!btn) return;
            btn.addEventListener('click', () => {
                const willOpen = !item.classList.contains('is-open');
                faqItems.forEach(other => {
                    other.classList.remove('is-open');
                    const otherBtn = other.querySelector('.faq-trigger');
                    if (otherBtn) otherBtn.setAttribute('aria-expanded', 'false');
                });
                if (willOpen) {
                    item.classList.add('is-open');
                    btn.setAttribute('aria-expanded', 'true');
                }
            });
        });
    }

    /* ----------------------------------------------------------------------
       11. Bagikan Info PSDB ke WhatsApp / Web Share
       ---------------------------------------------------------------------- */
    const sharePsdbBtn = document.getElementById('sharePsdbBtn');
    if (sharePsdbBtn) {
        sharePsdbBtn.addEventListener('click', async () => {
            const title = sharePsdbBtn.getAttribute('data-share-title') || document.title;
            const baseText = sharePsdbBtn.getAttribute('data-share-text') || '';
            const pageUrl = window.location.href;
            const fullText = `${baseText} ${pageUrl}`.trim();

            if (navigator.share && window.innerWidth <= 768) {
                try {
                    await navigator.share({ title, text: baseText, url: pageUrl });
                    return;
                } catch (e) {
                    if (e && e.name === 'AbortError') return;
                }
            }
            window.open(`https://wa.me/?text=${encodeURIComponent(fullText)}`, '_blank', 'noopener,noreferrer');
        });
    }
});
