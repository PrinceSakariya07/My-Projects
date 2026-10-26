/**
 * StudentHub Portal - Core Interactivity (Practical 4)
 * - Light/Dark Theme Switcher with localStorage persistence
 * - Responsive Hamburger Navigation Toggle
 * - Announcement / Carousel Slider
 * - Modal Popup Controls
 * - Dismissible Notification Alerts
 */

document.addEventListener('DOMContentLoaded', () => {
    // ==========================================
    // 1. Light / Dark Theme Switcher
    // ==========================================
    const themeToggleBtn = document.getElementById('themeToggleBtn');
    const savedTheme = localStorage.getItem('studenthub_theme');
    
    // Check saved theme or default to light
    if (savedTheme === 'dark') {
        document.body.classList.add('dark-theme');
        updateThemeIcon(true);
    }

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            document.body.classList.toggle('dark-theme');
            const isDark = document.body.classList.contains('dark-theme');
            localStorage.setItem('studenthub_theme', isDark ? 'dark' : 'light');
            updateThemeIcon(isDark);
        });
    }

    function updateThemeIcon(isDark) {
        if (!themeToggleBtn) return;
        const icon = themeToggleBtn.querySelector('i');
        if (icon) {
            if (isDark) {
                icon.className = 'fa-solid fa-sun';
                themeToggleBtn.setAttribute('title', 'Switch to Light Mode');
            } else {
                icon.className = 'fa-solid fa-moon';
                themeToggleBtn.setAttribute('title', 'Switch to Dark Mode');
            }
        }
    }

    // ==========================================
    // 2. Mobile Hamburger Menu Toggle
    // ==========================================
    const hamburgerBtn = document.getElementById('hamburgerBtn');
    const navLinks = document.getElementById('navLinks');

    if (hamburgerBtn && navLinks) {
        hamburgerBtn.addEventListener('click', () => {
            navLinks.classList.toggle('nav-active');
            const isOpen = navLinks.classList.contains('nav-active');
            const icon = hamburgerBtn.querySelector('i');
            if (icon) {
                icon.className = isOpen ? 'fa-solid fa-xmark' : 'fa-solid fa-bars';
            }
            hamburgerBtn.setAttribute('aria-expanded', isOpen);
        });

        // Close menu when clicking outside
        document.addEventListener('click', (e) => {
            if (!navLinks.contains(e.target) && !hamburgerBtn.contains(e.target) && navLinks.classList.contains('nav-active')) {
                navLinks.classList.remove('nav-active');
                const icon = hamburgerBtn.querySelector('i');
                if (icon) icon.className = 'fa-solid fa-bars';
            }
        });
    }

    // ==========================================
    // 3. Notification Banner Dismissal
    // ==========================================
    const bannerCloseBtn = document.getElementById('bannerCloseBtn');
    const topBanner = document.getElementById('topAnnouncementBanner');

    if (bannerCloseBtn && topBanner) {
        // Check if banner was dismissed in this session
        if (sessionStorage.getItem('banner_dismissed') === 'true') {
            topBanner.style.display = 'none';
        }

        bannerCloseBtn.addEventListener('click', () => {
            topBanner.style.opacity = '0';
            setTimeout(() => {
                topBanner.style.display = 'none';
                sessionStorage.setItem('banner_dismissed', 'true');
            }, 300);
        });
    }

    // ==========================================
    // 4. Content / Announcements Slider (Carousel)
    // ==========================================
    const carouselSlides = document.getElementById('carouselSlides');
    const prevBtn = document.getElementById('carouselPrev');
    const nextBtn = document.getElementById('carouselNext');
    const dotsContainer = document.getElementById('carouselDots');

    if (carouselSlides) {
        const slides = carouselSlides.querySelectorAll('.carousel-slide');
        let currentIndex = 0;
        const totalSlides = slides.length;
        let slideInterval;

        // Generate dot indicators dynamically
        if (dotsContainer && totalSlides > 0) {
            dotsContainer.innerHTML = '';
            for (let i = 0; i < totalSlides; i++) {
                const dot = document.createElement('div');
                dot.className = `carousel-dot ${i === 0 ? 'active' : ''}`;
                dot.addEventListener('click', () => goToSlide(i));
                dotsContainer.appendChild(dot);
            }
        }

        function updateSlider() {
            carouselSlides.style.transform = `translateX(-${currentIndex * 100}%)`;
            if (dotsContainer) {
                const dots = dotsContainer.querySelectorAll('.carousel-dot');
                dots.forEach((dot, idx) => {
                    dot.classList.toggle('active', idx === currentIndex);
                });
            }
        }

        function goToSlide(index) {
            currentIndex = index;
            if (currentIndex >= totalSlides) currentIndex = 0;
            if (currentIndex < 0) currentIndex = totalSlides - 1;
            updateSlider();
            resetAutoSlide();
        }

        if (nextBtn) {
            nextBtn.addEventListener('click', () => goToSlide(currentIndex + 1));
        }

        if (prevBtn) {
            prevBtn.addEventListener('click', () => goToSlide(currentIndex - 1));
        }

        function startAutoSlide() {
            slideInterval = setInterval(() => {
                goToSlide(currentIndex + 1);
            }, 5000);
        }

        function resetAutoSlide() {
            clearInterval(slideInterval);
            startAutoSlide();
        }

        startAutoSlide();
    }

    // ==========================================
    // 5. Interactive Modal Popup Handler
    // ==========================================
    const modalOverlay = document.getElementById('modalOverlay');
    const modalCloseBtn = document.getElementById('modalCloseBtn');
    const modalActionButtons = document.querySelectorAll('[data-open-modal]');

    if (modalOverlay) {
        // Open Modal Triggers
        modalActionButtons.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const title = btn.getAttribute('data-modal-title') || 'Details';
                const content = btn.getAttribute('data-modal-content') || 'Information details';
                
                const titleElem = document.getElementById('modalTitle');
                const bodyElem = document.getElementById('modalBody');
                
                if (titleElem) titleElem.textContent = title;
                if (bodyElem) bodyElem.innerHTML = content;

                modalOverlay.classList.add('active');
            });
        });

        // Close Modal
        if (modalCloseBtn) {
            modalCloseBtn.addEventListener('click', () => {
                modalOverlay.classList.remove('active');
            });
        }

        // Close by clicking backdrop
        modalOverlay.addEventListener('click', (e) => {
            if (e.target === modalOverlay) {
                modalOverlay.classList.remove('active');
            }
        });

        // Close by pressing Escape key
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && modalOverlay.classList.contains('active')) {
                modalOverlay.classList.remove('active');
            }
        });
    }

    // ==========================================
    // 6. Global Password Toggle visibility
    // ==========================================
    document.querySelectorAll('.password-toggle').forEach(btn => {
        btn.addEventListener('click', () => {
            const targetId = btn.getAttribute('data-target');
            const input = document.getElementById(targetId);
            const icon = btn.querySelector('i');
            if (input) {
                if (input.type === 'password') {
                    input.type = 'text';
                    if (icon) icon.className = 'fa-solid fa-eye-slash';
                } else {
                    input.type = 'password';
                    if (icon) icon.className = 'fa-solid fa-eye';
                }
            }
        });
    });
});
