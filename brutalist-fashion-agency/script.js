// ================================
// BRUTALIST FASHION AGENCY JS
// Neural Fashion Collective
// ================================

// Custom Cursor
const cursor = document.querySelector('.cursor-dot');

document.addEventListener('mousemove', (e) => {
    cursor.style.left = e.clientX + 'px';
    cursor.style.top = e.clientY + 'px';
});

// Cursor scale on hover
const interactiveElements = document.querySelectorAll('a, button, .service-card, .work-item');
interactiveElements.forEach(el => {
    el.addEventListener('mouseenter', () => {
        cursor.style.transform = 'scale(1.5)';
    });
    el.addEventListener('mouseleave', () => {
        cursor.style.transform = 'scale(1)';
    });
});

// Real-time Clock
function updateTime() {
    const now = new Date();
    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');
    const seconds = String(now.getSeconds()).padStart(2, '0');

    const timeElement = document.getElementById('currentTime');
    if (timeElement) {
        timeElement.textContent = `${hours}:${minutes}:${seconds}`;
    }
}

updateTime();
setInterval(updateTime, 1000);

// Animated Stats Counter
function animateStats() {
    const statNumbers = document.querySelectorAll('.stat-number');

    const observerOptions = {
        threshold: 0.5,
        rootMargin: '0px'
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const target = parseInt(entry.target.dataset.target);
                animateValue(entry.target, 0, target, 2000);
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    statNumbers.forEach(stat => observer.observe(stat));
}

function animateValue(element, start, end, duration) {
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;

    const timer = setInterval(() => {
        current += increment;
        if (current >= end) {
            element.textContent = end;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current);
        }
    }, 16);
}

// Initialize stats animation
animateStats();

// Glitch Effect on Scroll
let glitchTimeout;
window.addEventListener('scroll', () => {
    clearTimeout(glitchTimeout);

    glitchTimeout = setTimeout(() => {
        const glitchElements = document.querySelectorAll('.glitch');
        const randomElement = glitchElements[Math.floor(Math.random() * glitchElements.length)];

        if (randomElement) {
            randomElement.style.animation = 'none';
            setTimeout(() => {
                randomElement.style.animation = 'glitch 0.3s ease';
            }, 10);
        }
    }, 100);
});

// Parallax Effect for Floating Boxes
window.addEventListener('scroll', () => {
    const scrolled = window.pageYOffset;
    const boxes = document.querySelectorAll('.floating-box');

    boxes.forEach((box, index) => {
        const speed = 0.5 + (index * 0.2);
        const yPos = -(scrolled * speed);
        box.style.transform = `translateY(${yPos}px) rotate(${scrolled * 0.02}deg)`;
    });
});

// Form Submission Handler
const contactForm = document.querySelector('.contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
        e.preventDefault();

        const submitButton = contactForm.querySelector('.form-submit');
        const originalText = submitButton.innerHTML;

        // Simulate submission
        submitButton.innerHTML = '<span>PROCESSING...</span><span>⟳</span>';
        submitButton.style.pointerEvents = 'none';

        setTimeout(() => {
            submitButton.innerHTML = '<span>REQUEST SENT</span><span>✓</span>';
            submitButton.style.backgroundColor = '#00FF00';
            submitButton.style.color = '#000000';

            setTimeout(() => {
                submitButton.innerHTML = originalText;
                submitButton.style.backgroundColor = '';
                submitButton.style.color = '';
                submitButton.style.pointerEvents = '';
                contactForm.reset();
            }, 2000);
        }, 1500);
    });
}

// Smooth Scroll Enhancement
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Service Card Interaction
const serviceCards = document.querySelectorAll('.service-card');
serviceCards.forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.borderColor = '#FF0000';
    });

    card.addEventListener('mouseleave', function() {
        this.style.borderColor = '#000000';
    });
});

// Work Item Hover Effect
const workItems = document.querySelectorAll('.work-item');
workItems.forEach(item => {
    const image = item.querySelector('.work-image');

    item.addEventListener('mouseenter', function() {
        const category = this.dataset.category;
        const info = this.querySelector('.work-info');
        info.style.backgroundColor = '#000000';
        info.style.color = '#FFFFFF';

        // Random glitch effect
        if (Math.random() > 0.5) {
            image.style.animation = 'glitch 0.3s ease';
            setTimeout(() => {
                image.style.animation = '';
            }, 300);
        }
    });

    item.addEventListener('mouseleave', function() {
        const info = this.querySelector('.work-info');
        info.style.backgroundColor = '';
        info.style.color = '';
    });
});

// Intersection Observer for Fade-in Animations
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const fadeInObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Apply fade-in to sections
const sections = document.querySelectorAll('.services, .work, .about, .contact');
sections.forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(30px)';
    section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    fadeInObserver.observe(section);
});

// Random Glitch Effect on Title
setInterval(() => {
    const glitchElements = document.querySelectorAll('.hero-title .glitch');
    if (Math.random() > 0.7) {
        const randomElement = glitchElements[Math.floor(Math.random() * glitchElements.length)];

        // Create glitch effect with pseudo-elements
        const originalText = randomElement.textContent;
        const glitchChars = '!@#$%^&*()_+-=[]{}|;:,.<>?';

        let glitchText = '';
        for (let i = 0; i < originalText.length; i++) {
            if (Math.random() > 0.7) {
                glitchText += glitchChars[Math.floor(Math.random() * glitchChars.length)];
            } else {
                glitchText += originalText[i];
            }
        }

        randomElement.textContent = glitchText;

        setTimeout(() => {
            randomElement.textContent = originalText;
        }, 50);
    }
}, 3000);

// Keyboard Navigation Enhancement
document.addEventListener('keydown', (e) => {
    // Press 'G' to go to top
    if (e.key === 'g' || e.key === 'G') {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    // Press 'B' to go to bottom
    if (e.key === 'b' || e.key === 'B') {
        window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
    }
});

// Grid Overlay Animation
const gridOverlay = document.querySelector('.grid-overlay');
let gridRotation = 0;

setInterval(() => {
    gridRotation += 0.1;
    if (gridOverlay) {
        gridOverlay.style.transform = `rotate(${Math.sin(gridRotation) * 2}deg)`;
    }
}, 50);

// Console Easter Egg
console.log('%c NEURAL FASHION COLLECTIVE ', 'background: #000; color: #fff; font-size: 20px; font-family: monospace; padding: 10px;');
console.log('%c Computational Creativity for the Post-Digital Era ', 'background: #ff0000; color: #000; font-size: 12px; font-family: monospace; padding: 5px;');
console.log('%c We are hiring! Contact: careers@neuralfashion.ai ', 'color: #808080; font-size: 10px; font-family: monospace;');

// Performance Monitoring
if (window.performance) {
    window.addEventListener('load', () => {
        setTimeout(() => {
            const perfData = window.performance.timing;
            const pageLoadTime = perfData.loadEventEnd - perfData.navigationStart;
            console.log(`%c Page loaded in ${pageLoadTime}ms`, 'color: #00ff00; font-family: monospace;');
        }, 0);
    });
}

// Add loading class removal
window.addEventListener('load', () => {
    document.body.classList.add('loaded');
});

// Prevent form auto-fill styling
setTimeout(() => {
    const inputs = document.querySelectorAll('.form-input');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.setAttribute('autocomplete', 'off');
        });
    });
}, 100);
