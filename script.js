document.addEventListener('DOMContentLoaded', () => {

    const revealElements = document.querySelectorAll('article, .glass-card');

    revealElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(40px) scale(0.97)';
        el.style.transition = 'opacity 0.55s ease, transform 0.55s ease';
    });

    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0) scale(1)';
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.07 });

    revealElements.forEach(el => revealObserver.observe(el));
    // Contact form — native HTML submission to Formspree
    // No JS fetch needed — form has method="POST" action="https://formspree.io/f/mvzvgolp"


    // Hero buttons scroll
    document.querySelectorAll('button').forEach(btn => {
        const text = btn.textContent.trim();
        if (text === 'View Projects') {
            btn.addEventListener('click', () => {
                document.getElementById('projects').scrollIntoView({ behavior: 'smooth', block: 'start' });
            });
        } else if (text === 'Contact') {
            btn.addEventListener('click', () => {
                document.getElementById('contact').scrollIntoView({ behavior: 'smooth', block: 'start' });
            });
        }
    });

    // Nav smooth scroll
    const navMap = {
        'Home': 'hero',
        'About': 'about',
        'Skills': 'skills',
        'Projects': 'projects',
        'Achievements': 'achievements',
        'Certifications': 'certifications',
        'Education': 'education',
        'Contact': 'contact'
    };

    document.querySelectorAll('nav button').forEach(btn => {
        const label = btn.textContent.trim();
        if (navMap[label]) {
            btn.addEventListener('click', () => {
                const target = document.getElementById(navMap[label]);
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        }
    });


    // Scroll Animations (Fade-Up effect & Progress bar init)
    const fadeElements = document.querySelectorAll('.fade-up');
    const appearOptions = {
        threshold: 0.1,
        rootMargin: "0px 0px -50px 0px"
    };

    const appearOnScroll = new IntersectionObserver(function(entries, observer) {
        entries.forEach(entry => {
            if (!entry.isIntersecting) {
                return;
            } else {
                entry.target.classList.add('appear');
                observer.unobserve(entry.target);
            }
        });
    }, appearOptions);

    fadeElements.forEach(el => {
        appearOnScroll.observe(el);
    });

    // Initialize tsParticles — DevOps Cloud Network Theme
    if (typeof tsParticles !== 'undefined') {
        tsParticles.load("tsparticles", {
            background: { color: { value: "transparent" } },
            fpsLimit: 60,
            interactivity: {
                events: {
                    onClick: { enable: true, mode: "push" },
                    onHover: { enable: true, mode: "grab" },
                    resize: true,
                },
                modes: {
                    push: { quantity: 2 },
                    grab: { distance: 160, links: { opacity: 0.5, color: "#3b82f6" } },
                },
            },
            particles: {
                color: {
                    value: ["#3b82f6", "#8b5cf6", "#06b6d4", "#10b981"],
                },
                links: {
                    color: "#3b82f6",
                    distance: 160,
                    enable: true,
                    opacity: 0.15,
                    width: 1,
                    triangles: { enable: false },
                },
                move: {
                    direction: "none",
                    enable: true,
                    outModes: { default: "bounce" },
                    random: true,
                    speed: 0.5,
                    straight: false,
                },
                number: {
                    density: { enable: true, area: 1000 },
                    value: 55,
                },
                opacity: {
                    value: { min: 0.2, max: 0.6 },
                    animation: { enable: true, speed: 0.8, minimumValue: 0.1 },
                },
                shape: { type: "circle" },
                size: {
                    value: { min: 1, max: 3 },
                    animation: { enable: true, speed: 1.5, minimumValue: 0.5 },
                },
            },
            detectRetina: true,
        });
    }
});
