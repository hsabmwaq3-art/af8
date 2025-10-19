// Car Services UAE Website JavaScript

document.addEventListener('DOMContentLoaded', function() {
    
    // Mobile Navigation Toggle
    const navToggle = document.createElement('button');
    navToggle.className = 'nav-toggle';
    navToggle.innerHTML = '<i class="fas fa-bars"></i>';
    navToggle.style.display = 'none';
    
    // Add mobile menu functionality
    function initMobileMenu() {
        const navigation = document.querySelector('.navigation .container');
        const navMenu = document.querySelector('.nav-menu');
        
        if (window.innerWidth <= 768) {
            if (!navigation.querySelector('.nav-toggle')) {
                navigation.insertBefore(navToggle, navMenu);
                navToggle.style.display = 'block';
                navToggle.style.background = '#2a5298';
                navToggle.style.color = 'white';
                navToggle.style.border = 'none';
                navToggle.style.padding = '10px 15px';
                navToggle.style.borderRadius = '5px';
                navToggle.style.fontSize = '1.2rem';
                navToggle.style.cursor = 'pointer';
                navToggle.style.margin = '10px 0';
                
                navMenu.style.display = 'none';
                
                navToggle.addEventListener('click', function() {
                    if (navMenu.style.display === 'none') {
                        navMenu.style.display = 'flex';
                        navMenu.style.flexDirection = 'column';
                        this.innerHTML = '<i class="fas fa-times"></i>';
                    } else {
                        navMenu.style.display = 'none';
                        this.innerHTML = '<i class="fas fa-bars"></i>';
                    }
                });
            }
        } else {
            const existingToggle = navigation.querySelector('.nav-toggle');
            if (existingToggle) {
                existingToggle.remove();
            }
            navMenu.style.display = 'flex';
        }
    }
    
    // Initialize mobile menu
    initMobileMenu();
    
    // Update on resize
    window.addEventListener('resize', initMobileMenu);
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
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
    
    // Phone number formatting and validation
    function formatPhoneNumber(phoneNumber) {
        // Remove all non-digits
        const cleaned = phoneNumber.replace(/\D/g, '');
        
        // Check if it starts with UAE country code
        if (cleaned.startsWith('971')) {
            return '+' + cleaned;
        } else if (cleaned.startsWith('0')) {
            return '+971' + cleaned.substring(1);
        } else if (cleaned.length === 9) {
            return '+971' + cleaned;
        }
        return phoneNumber;
    }
    
    // Track phone clicks for analytics
    document.querySelectorAll('a[href^="tel:"]').forEach(link => {
        link.addEventListener('click', function() {
            // Analytics tracking can be added here
            console.log('Phone number clicked: ' + this.href);
            
            // Optional: Show confirmation dialog on mobile
            if (window.innerWidth <= 768) {
                const phoneNumber = this.href.replace('tel:', '');
                if (confirm('هل تريد الاتصال بالرقم: ' + phoneNumber + '؟')) {
                    return true;
                } else {
                    return false;
                }
            }
        });
    });
    
    // Track WhatsApp clicks
    document.querySelectorAll('a[href*="wa.me"]').forEach(link => {
        link.addEventListener('click', function() {
            console.log('WhatsApp clicked: ' + this.href);
        });
    });
    
    // Lazy loading for images
    function lazyLoadImages() {
        const images = document.querySelectorAll('img[data-src]');
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });
        
        images.forEach(img => imageObserver.observe(img));
    }
    
    // Initialize lazy loading
    lazyLoadImages();
    
    // Scroll animations
    function animateOnScroll() {
        const elements = document.querySelectorAll('.service-card, .emirate-card');
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.animation = 'fadeInUp 0.8s ease-out forwards';
                }
            });
        }, { threshold: 0.1 });
        
        elements.forEach(el => observer.observe(el));
    }
    
    // Add CSS for animation
    const style = document.createElement('style');
    style.textContent = `
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
    `;
    document.head.appendChild(style);
    
    // Initialize scroll animations
    animateOnScroll();
    
    // Form validation (if forms exist)
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const phoneInputs = form.querySelectorAll('input[type="tel"]');
            
            phoneInputs.forEach(input => {
                const formatted = formatPhoneNumber(input.value);
                if (!formatted.startsWith('+971')) {
                    e.preventDefault();
                    alert('يرجى إدخال رقم هاتف صحيح للإمارات العربية المتحدة');
                    input.focus();
                    return false;
                }
                input.value = formatted;
            });
        });
    });
    
    // Add structured data for better SEO
    function addStructuredData() {
        const structuredData = {
            "@context": "https://schema.org",
            "@type": "LocalBusiness",
            "name": "خدمات السيارات الإمارات",
            "description": "خدمات سيارات شاملة في دولة الإمارات العربية المتحدة - ونش، صيانة، طوارئ",
            "telephone": "+971588410700",
            "url": window.location.origin,
            "serviceArea": [
                {
                    "@type": "State",
                    "name": "دبي"
                },
                {
                    "@type": "State", 
                    "name": "أبوظبي"
                },
                {
                    "@type": "State",
                    "name": "الشارقة"
                },
                {
                    "@type": "State",
                    "name": "عجمان"
                },
                {
                    "@type": "State",
                    "name": "الفجيرة"
                },
                {
                    "@type": "State",
                    "name": "رأس الخيمة"
                },
                {
                    "@type": "State",
                    "name": "أم القيوين"
                }
            ],
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "خدمات السيارات",
                "itemListElement": [
                    {
                        "@type": "Offer",
                        "itemOffered": {
                            "@type": "Service",
                            "name": "خدمة الونش"
                        }
                    },
                    {
                        "@type": "Offer", 
                        "itemOffered": {
                            "@type": "Service",
                            "name": "صيانة السيارات"
                        }
                    },
                    {
                        "@type": "Offer",
                        "itemOffered": {
                            "@type": "Service", 
                            "name": "خدمات الطوارئ"
                        }
                    }
                ]
            }
        };
        
        const script = document.createElement('script');
        script.type = 'application/ld+json';
        script.textContent = JSON.stringify(structuredData);
        document.head.appendChild(script);
    }
    
    // Add structured data
    addStructuredData();
    
    // Performance optimization - preload critical resources
    function preloadResources() {
        const criticalResources = [
            'https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap',
            'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css'
        ];
        
        criticalResources.forEach(resource => {
            const link = document.createElement('link');
            link.rel = 'preload';
            link.as = 'style';
            link.href = resource;
            document.head.appendChild(link);
        });
    }
    
    // Initialize preloading
    preloadResources();
    
    // Add click tracking for better analytics
    function trackClicks() {
        document.addEventListener('click', function(e) {
            const target = e.target.closest('a');
            if (target) {
                const href = target.href;
                const text = target.textContent.trim();
                
                // Track different types of clicks
                if (href.includes('tel:')) {
                    console.log('Phone click tracked:', href);
                } else if (href.includes('wa.me')) {
                    console.log('WhatsApp click tracked:', href);
                } else if (href.includes('.html')) {
                    console.log('Internal page click:', href);
                }
            }
        });
    }
    
    // Initialize click tracking
    trackClicks();
    
    // Add search functionality (basic)
    function addSearchFunctionality() {
        const searchInput = document.createElement('input');
        searchInput.type = 'search';
        searchInput.placeholder = 'بحث في الموقع...';
        searchInput.className = 'site-search';
        
        // Add search styles
        const searchStyle = document.createElement('style');
        searchStyle.textContent = `
            .site-search {
                padding: 10px 15px;
                border: 2px solid #ddd;
                border-radius: 25px;
                font-size: 1rem;
                width: 200px;
                margin: 10px;
                font-family: 'Cairo', sans-serif;
                direction: rtl;
            }
            .site-search:focus {
                outline: none;
                border-color: #2a5298;
            }
        `;
        document.head.appendChild(searchStyle);
        
        // Simple search functionality
        searchInput.addEventListener('input', function() {
            const query = this.value.toLowerCase();
            const content = document.body.textContent.toLowerCase();
            
            if (query.length > 2) {
                // Highlight search results
                if (content.includes(query)) {
                    console.log('Search found results for:', query);
                }
            }
        });
    }
    
    // Cookie consent (for compliance)
    function showCookieConsent() {
        if (!localStorage.getItem('cookieConsent')) {
            const consent = document.createElement('div');
            consent.className = 'cookie-consent';
            consent.innerHTML = `
                <div style="position: fixed; bottom: 0; left: 0; right: 0; background: #2c3e50; color: white; padding: 20px; text-align: center; z-index: 10000;">
                    <p style="margin: 0 0 15px 0;">نحن نستخدم ملفات تعريف الارتباط لتحسين تجربتك على موقعنا</p>
                    <button onclick="acceptCookies()" style="background: #28a745; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer; margin: 0 10px;">موافق</button>
                    <button onclick="declineCookies()" style="background: #dc3545; color: white; border: none; padding: 10px 20px; border-radius: 5px; cursor: pointer;">رفض</button>
                </div>
            `;
            document.body.appendChild(consent);
            
            // Global functions for cookie consent
            window.acceptCookies = function() {
                localStorage.setItem('cookieConsent', 'accepted');
                consent.remove();
            };
            
            window.declineCookies = function() {
                localStorage.setItem('cookieConsent', 'declined');
                consent.remove();
            };
        }
    }
    
    // Show cookie consent
    showCookieConsent();
    
    // Page loading optimization
    window.addEventListener('load', function() {
        // Remove any loading indicators
        const loader = document.querySelector('.loading');
        if (loader) {
            loader.remove();
        }
        
        // Optimize images
        document.querySelectorAll('img').forEach(img => {
            img.loading = 'lazy';
        });
    });
    
    console.log('Car Services UAE Website - JavaScript Loaded Successfully');
});

// Additional utility functions
function shareOnWhatsApp(text, url) {
    const message = encodeURIComponent(text + ' ' + url);
    window.open(`https://wa.me/?text=${message}`, '_blank');
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        alert('تم نسخ النص بنجاح');
    });
}

// SEO improvements
function updatePageTitle(newTitle) {
    document.title = newTitle + ' | خدمات السيارات الإمارات';
}

function updateMetaDescription(description) {
    let metaDesc = document.querySelector('meta[name="description"]');
    if (!metaDesc) {
        metaDesc = document.createElement('meta');
        metaDesc.name = 'description';
        document.head.appendChild(metaDesc);
    }
    metaDesc.content = description;
}