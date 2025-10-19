#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UAE Car Services Website Generator
Creates multiple SEO-optimized pages for different emirates, cities, and services
"""

import os
import json
from datetime import datetime

# UAE Emirates and their major cities/areas
UAE_DATA = {
    "dubai": {
        "name": "دبي",
        "areas": [
            "دبي مارينا", "وسط دبي", "جميرا", "النخلة", "برج خليفة", "دبي مول",
            "جي بي ار", "ديرة", "بر دبي", "الصفوح", "أم سقيم", "المطار",
            "القرهود", "مردف", "المزهر", "الخوانيج", "البرشاء", "الورقاء",
            "دبي لاند", "دبي الجنوب", "جبل علي", "الجداف", "فستيفال سيتي",
            "سيتي ووك", "بوكس بارك", "لامير", "الممزر", "الراشدية"
        ],
        "description": "إمارة دبي هي أشهر إمارات دولة الإمارات العربية المتحدة وتشتهر بناطحات السحاب والشواطئ الجميلة",
        "coordinates": {"lat": 25.2048, "lng": 55.2708}
    },
    "abudhabi": {
        "name": "أبوظبي", 
        "areas": [
            "جزيرة ياس", "الكورنيش", "المرور", "خليفة سيتي", "الرياض", "المصفح",
            "بني ياس", "شخبوط سيتي", "الوثبة", "الشامخة", "العين", "الظفرة",
            "ليوا", "المدينة الرياضية", "جزيرة السعديات", "الريم", "الهيلي",
            "الجيمي", "النعيمية", "الروضة", "المعترض", "زاخر", "الخالدية",
            "النهيان", "المشرف", "الكرامة", "التوحيد", "البطين"
        ],
        "description": "إمارة أبوظبي هي عاصمة دولة الإمارات العربية المتحدة وأكبر الإمارات مساحة",
        "coordinates": {"lat": 24.4539, "lng": 54.3773}
    },
    "sharjah": {
        "name": "الشارقة",
        "areas": [
            "وسط الشارقة", "المجاز", "الراشدية", "الطوار", "النهدة", "الروضة",
            "القاسمية", "الخان", "الغافية", "الرقة", "القرائن", "الحليو",
            "الصناعية", "مطار الشارقة", "الخالدية", "الرمثة", "الذيد",
            "خورفكان", "كلباء", "دبا الحصن", "الحمرية", "الطيبة", "الدراري",
            "الجزيرة الحمراء", "المدينة الجامعية", "المنطقة الحرة"
        ],
        "description": "إمارة الشارقة تُعرف بالعاصمة الثقافية لدولة الإمارات العربية المتحدة",
        "coordinates": {"lat": 25.3373, "lng": 55.4120}
    },
    "ajman": {
        "name": "عجمان",
        "areas": [
            "وسط عجمان", "الراشدية", "النعيمية", "الجرف", "مشيرف", "المويهات",
            "الحميدية", "الروضة", "البستان", "الكورنيش", "المنامة", "مصفوت"
        ],
        "description": "إمارة عجمان أصغر الإمارات السبع وتتميز بشواطئها الجميلة",
        "coordinates": {"lat": 25.4052, "lng": 55.5136}
    },
    "fujairah": {
        "name": "الفجيرة",
        "areas": [
            "وسط الفجيرة", "الكورنيش", "القريا", "دبا", "مسافي", "البدية",
            "الطويين", "الحيل", "الصرود", "شوكة", "الأقاح", "الفقيت"
        ],
        "description": "إمارة الفجيرة تقع على الساحل الشرقي وتتميز بجبالها وشواطئها",
        "coordinates": {"lat": 25.1288, "lng": 56.3264}
    },
    "rak": {
        "name": "رأس الخيمة",
        "areas": [
            "وسط رأس الخيمة", "الرمس", "الجزيرة الحمراء", "الحمرا", "المعيريض",
            "النخيل", "الخوانيج", "شعم", "خت", "الغيل", "دقداقة"
        ],
        "description": "إمارة رأس الخيمة تشتهر بجبل جيس وأنشطتها السياحية المتنوعة",
        "coordinates": {"lat": 25.7889, "lng": 55.9598}
    },
    "uaq": {
        "name": "أم القيوين",
        "areas": [
            "وسط أم القيوين", "الراشد", "فلج المعلا", "السلمة", "الدرة"
        ],
        "description": "إمارة أم القيوين تتميز بطبيعتها الهادئة وشواطئها المميزة",
        "coordinates": {"lat": 25.5644, "lng": 55.6884}
    }
}

# Car services offered
SERVICES = {
    "winch": {
        "name": "ونش",
        "description": "خدمة ونش سيارات سريعة ومضمونة",
        "keywords": ["ونش", "سحب سيارات", "نقل سيارات", "إنقاذ سيارات"]
    },
    "repair": {
        "name": "صيانة سيارات",
        "description": "خدمات صيانة وإصلاح السيارات",
        "keywords": ["صيانة", "إصلاح", "تصليح سيارات", "ورشة"]
    },
    "emergency": {
        "name": "طوارئ",
        "description": "خدمات طوارئ السيارات على مدار الساعة",
        "keywords": ["طوارئ", "استغاثة", "مساعدة فورية", "خدمة 24/7"]
    },
    "battery": {
        "name": "بطارية",
        "description": "خدمات بطارية السيارات وإعادة الشحن",
        "keywords": ["بطارية", "شحن بطارية", "تغيير بطارية", "تشغيل سيارة"]
    },
    "tire": {
        "name": "إطارات",
        "description": "خدمات الإطارات وتغيير العجلات",
        "keywords": ["إطارات", "تغيير إطار", "بنشر", "عجلات"]
    }
}

def create_html_template(title, description, keywords, content, breadcrumb=""):
    """Create HTML template with SEO optimization"""
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="{description}">
    <meta name="keywords" content="{keywords}">
    <meta name="author" content="خدمات السيارات الإمارات">
    <meta name="robots" content="index, follow">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:type" content="website">
    <meta property="og:locale" content="ar_AE">
    <title>{title} | خدمات السيارات الإمارات | 0588410700</title>
    
    <link rel="stylesheet" href="{"../" if breadcrumb else ""}styles.css">
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <link rel="canonical" href="https://yourwebsite.com/{breadcrumb}">
    
    <!-- Structured Data -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "{title}",
        "description": "{description}",
        "telephone": "+971588410700",
        "url": "https://yourwebsite.com",
        "address": {{
            "@type": "PostalAddress",
            "addressCountry": "AE"
        }},
        "openingHours": "Mo-Su 00:00-23:59",
        "priceRange": "$$"
    }}
    </script>
</head>
<body>
    <!-- Header -->
    <header class="header">
        <div class="container">
            <div class="header-content">
                <div class="logo">
                    <h1><i class="fas fa-car"></i> خدمات السيارات الإمارات</h1>
                </div>
                <div class="contact-info">
                    <a href="tel:+971588410700" class="phone-btn">
                        <i class="fas fa-phone"></i> 0588410700
                    </a>
                    <a href="https://wa.me/971588410700" class="whatsapp-btn" target="_blank">
                        <i class="fab fa-whatsapp"></i> واتساب
                    </a>
                </div>
            </div>
        </div>
    </header>

    <!-- Navigation -->
    <nav class="navigation">
        <div class="container">
            <ul class="nav-menu">
                <li><a href="{"../" if breadcrumb else ""}index.html">الرئيسية</a></li>
                <li><a href="{"../" if breadcrumb else ""}emirates/dubai.html">دبي</a></li>
                <li><a href="{"../" if breadcrumb else ""}emirates/abudhabi.html">أبوظبي</a></li>
                <li><a href="{"../" if breadcrumb else ""}emirates/sharjah.html">الشارقة</a></li>
                <li><a href="{"../" if breadcrumb else ""}contact.html">اتصل بنا</a></li>
            </ul>
        </div>
    </nav>

    {content}

    <!-- Contact CTA -->
    <section class="contact-cta">
        <div class="container">
            <h2>هل تحتاج مساعدة فورية؟</h2>
            <p>اتصل بنا الآن للحصول على خدمة سريعة ومضمونة</p>
            <div class="cta-buttons">
                <a href="tel:+971588410700" class="btn-primary large">
                    <i class="fas fa-phone"></i> 0588410700
                </a>
                <a href="https://wa.me/971588410700" class="btn-whatsapp large" target="_blank">
                    <i class="fab fa-whatsapp"></i> واتساب مباشر
                </a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="footer">
        <div class="container">
            <div class="footer-content">
                <div class="footer-section">
                    <h3>خدمات السيارات الإمارات</h3>
                    <p>أفضل خدمات السيارات في دولة الإمارات العربية المتحدة</p>
                    <div class="contact-info">
                        <p><i class="fas fa-phone"></i> 0588410700</p>
                        <p><i class="fas fa-map-marker-alt"></i> جميع إمارات الدولة</p>
                        <p><i class="fas fa-clock"></i> 24/7 خدمة على مدار الساعة</p>
                    </div>
                </div>
            </div>
            
            <div class="footer-bottom">
                <p>&copy; 2024 خدمات السيارات الإمارات - جميع الحقوق محفوظة</p>
            </div>
        </div>
    </footer>

    <!-- Fixed Buttons -->
    <div class="whatsapp-fixed">
        <a href="https://wa.me/971588410700" target="_blank">
            <i class="fab fa-whatsapp"></i>
        </a>
    </div>

    <div class="phone-fixed">
        <a href="tel:+971588410700">
            <i class="fas fa-phone"></i>
        </a>
    </div>

    <script src="{"../" if breadcrumb else ""}script.js"></script>
</body>
</html>"""

def create_emirate_page(emirate_key, emirate_data):
    """Create emirate-specific page"""
    name = emirate_data['name']
    areas = emirate_data['areas']
    description = emirate_data['description']
    
    content = f"""
    <!-- Hero Section -->
    <section class="hero" style="background: linear-gradient(135deg, #ff6b6b 0%, #ffa500 100%);">
        <div class="container">
            <div class="hero-content">
                <h1>خدمات السيارات في {name}</h1>
                <p>{description}</p>
                <p>ونش، صيانة، طوارئ 24/7 في جميع مناطق {name}</p>
                <div class="hero-buttons">
                    <a href="tel:+971588410700" class="btn-primary">
                        <i class="fas fa-phone"></i> اتصل الآن
                    </a>
                    <a href="https://wa.me/971588410700?text=أحتاج خدمة في {name}" class="btn-secondary" target="_blank">
                        <i class="fab fa-whatsapp"></i> واتساب
                    </a>
                </div>
            </div>
        </div>
    </section>

    <!-- Areas Section -->
    <section class="services">
        <div class="container">
            <h2 class="section-title">المناطق التي نخدمها في {name}</h2>
            <div class="services-grid">
    """
    
    # Add areas
    for i, area in enumerate(areas):
        if i % 3 == 0:
            content += f"""
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-map-marker-alt"></i>
                    </div>
                    <h3>خدمات {area}</h3>
                    <p>ونش وصيانة سيارات في منطقة {area}</p>
                    <ul>
                        <li>ونش {area}</li>
                        <li>صيانة {area}</li>
                        <li>طوارئ {area}</li>
                        <li>بطارية {area}</li>
                    </ul>
                    <a href="../areas/{area.replace(' ', '-')}.html" class="service-link">خدماتنا في {area}</a>
                </div>
            """
    
    content += """
            </div>
        </div>
    </section>
    """
    
    # Create article content about the emirate
    content += f"""
    <!-- Article Section -->
    <section class="article-section">
        <div class="container">
            <article>
                <h2>دليل خدمات السيارات في {name}</h2>
                
                <h3>لماذا تختار خدماتنا في {name}؟</h3>
                <p>{description}. نحن نوفر خدمات شاملة للسيارات في جميع أنحاء {name} بأعلى معايير الجودة والمهنية.</p>
                
                <h3>خدماتنا المتاحة في {name}</h3>
                <ul>
                    <li><strong>خدمة الونش:</strong> متاحة 24/7 في جميع مناطق {name}</li>
                    <li><strong>صيانة السيارات:</strong> مراكز صيانة معتمدة</li>
                    <li><strong>خدمات الطوارئ:</strong> استجابة فورية</li>
                    <li><strong>خدمات البطارية:</strong> شحن وتغيير البطاريات</li>
                </ul>
                
                <h3>المناطق المخدومة في {name}</h3>
                <p>نغطي جميع المناطق الرئيسية في {name} بما في ذلك:</p>
                <div class="areas-grid">
    """
    
    for area in areas[:12]:  # Show first 12 areas
        content += f'<span class="area-tag">{area}</span>'
    
    content += f"""
                </div>
                
                <h3>معلومات الاتصال للطوارئ في {name}</h3>
                <div class="emergency-info">
                    <p><strong>رقم الطوارئ:</strong> 0588410700</p>
                    <p><strong>واتساب:</strong> متاح على مدار الساعة</p>
                    <p><strong>وقت الاستجابة:</strong> 15-30 دقيقة حسب المنطقة</p>
                </div>
            </article>
        </div>
    </section>
    """
    
    title = f"خدمات السيارات في {name} - ونش وصيانة"
    desc = f"أفضل خدمات السيارات في {name}. ونش، صيانة، طوارئ 24/7. اتصل 0588410700"
    keywords = f"خدمات سيارات {name}, ونش {name}, صيانة {name}, طوارئ {name}, " + ", ".join(areas[:10])
    
    return create_html_template(title, desc, keywords, content, f"emirates/{emirate_key}.html")

def create_area_page(emirate_key, emirate_name, area_name):
    """Create area-specific page"""
    content = f"""
    <!-- Hero Section -->
    <section class="hero" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
        <div class="container">
            <div class="hero-content">
                <h1>خدمات السيارات في {area_name}</h1>
                <p>أفضل خدمات السيارات في منطقة {area_name} - {emirate_name}</p>
                <div class="hero-buttons">
                    <a href="tel:+971588410700" class="btn-primary">
                        <i class="fas fa-phone"></i> اتصل الآن
                    </a>
                    <a href="https://wa.me/971588410700?text=أحتاج خدمة في {area_name}" class="btn-secondary" target="_blank">
                        <i class="fab fa-whatsapp"></i> واتساب
                    </a>
                </div>
            </div>
        </div>
    </section>

    <!-- Services Section -->
    <section class="services">
        <div class="container">
            <h2 class="section-title">خدماتنا في {area_name}</h2>
            <div class="services-grid">
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-truck"></i>
                    </div>
                    <h3>ونش {area_name}</h3>
                    <p>خدمة ونش سريعة في {area_name}</p>
                    <ul>
                        <li>ونش على مدار الساعة</li>
                        <li>أسعار تنافسية</li>
                        <li>وصول سريع</li>
                        <li>فريق مهني</li>
                    </ul>
                    <div class="price-range">150-200 درهم</div>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-tools"></i>
                    </div>
                    <h3>صيانة السيارات {area_name}</h3>
                    <p>مركز صيانة معتمد في {area_name}</p>
                    <ul>
                        <li>صيانة دورية</li>
                        <li>إصلاح الأعطال</li>
                        <li>قطع غيار أصلية</li>
                        <li>ضمان الخدمة</li>
                    </ul>
                    <div class="price-range">حسب نوع الخدمة</div>
                </div>
                
                <div class="service-card">
                    <div class="service-icon">
                        <i class="fas fa-battery-quarter"></i>
                    </div>
                    <h3>خدمة البطارية {area_name}</h3>
                    <p>شحن وتغيير البطاريات في {area_name}</p>
                    <ul>
                        <li>شحن فوري</li>
                        <li>تغيير البطارية</li>
                        <li>فحص النظام</li>
                        <li>ضمان البطارية</li>
                    </ul>
                    <div class="price-range">80-150 درهم</div>
                </div>
            </div>
        </div>
    </section>

    <!-- Area Info -->
    <section class="article-section">
        <div class="container">
            <article>
                <h2>معلومات عن خدماتنا في {area_name}</h2>
                
                <h3>منطقة {area_name}</h3>
                <p>منطقة {area_name} هي واحدة من المناطق المهمة في إمارة {emirate_name}. نوفر خدمات شاملة للسيارات في هذه المنطقة بأعلى معايير الجودة.</p>
                
                <h3>خدماتنا المتوفرة</h3>
                <ul>
                    <li>ونش {area_name} - خدمة سحب ونقل السيارات</li>
                    <li>صيانة سيارات {area_name} - إصلاح وصيانة شاملة</li>
                    <li>طوارئ {area_name} - خدمة على مدار الساعة</li>
                    <li>بطارية {area_name} - شحن وتغيير البطاريات</li>
                    <li>إطارات {area_name} - تغيير وإصلاح الإطارات</li>
                </ul>
                
                <h3>لماذا نحن الخيار الأفضل في {area_name}؟</h3>
                <ul>
                    <li>خبرة طويلة في منطقة {area_name}</li>
                    <li>فريق عمل مدرب ومؤهل</li>
                    <li>معدات حديثة ومتطورة</li>
                    <li>أسعار تنافسية وشفافة</li>
                    <li>خدمة عملاء متميزة</li>
                </ul>
                
                <div class="contact-area">
                    <h3>اتصل بنا لخدمة {area_name}</h3>
                    <p>للحصول على خدمة سريعة في {area_name}:</p>
                    <p><strong>الهاتف:</strong> 0588410700</p>
                    <p><strong>واتساب:</strong> متاح 24/7</p>
                </div>
            </article>
        </div>
    </section>
    """
    
    title = f"خدمات السيارات في {area_name} - ونش وصيانة"
    desc = f"أفضل خدمات السيارات في {area_name}، {emirate_name}. ونش، صيانة، طوارئ. اتصل 0588410700"
    keywords = f"خدمات سيارات {area_name}, ونش {area_name}, صيانة {area_name}, طوارئ {area_name}, {emirate_name}"
    
    return create_html_template(title, desc, keywords, content, f"areas/{area_name.replace(' ', '-')}.html")

def create_service_area_page(service_key, service_data, emirate_key, emirate_name, area_name):
    """Create service + area specific page"""
    service_name = service_data['name']
    service_desc = service_data['description']
    
    content = f"""
    <!-- Hero Section -->
    <section class="hero" style="background: linear-gradient(135deg, #2a5298 0%, #1e3c72 100%);">
        <div class="container">
            <div class="hero-content">
                <h1>{service_name} {area_name}</h1>
                <p>{service_desc} في منطقة {area_name} - {emirate_name}</p>
                <div class="hero-buttons">
                    <a href="tel:+971588410700" class="btn-primary">
                        <i class="fas fa-phone"></i> اطلب الخدمة الآن
                    </a>
                    <a href="https://wa.me/971588410700?text=أحتاج {service_name} في {area_name}" class="btn-secondary" target="_blank">
                        <i class="fab fa-whatsapp"></i> واتساب
                    </a>
                </div>
            </div>
        </div>
    </section>

    <!-- Service Details -->
    <section class="services">
        <div class="container">
            <h2 class="section-title">{service_name} في {area_name}</h2>
            
            <div class="service-details">
                <div class="service-info">
                    <h3>تفاصيل الخدمة</h3>
                    <p>{service_desc} بأعلى معايير الجودة والمهنية في منطقة {area_name}.</p>
                    
                    <h4>مميزات خدمتنا:</h4>
                    <ul>
                        <li>خدمة سريعة ومضمونة</li>
                        <li>فريق عمل متخصص</li>
                        <li>معدات حديثة</li>
                        <li>أسعار تنافسية</li>
                        <li>ضمان على الخدمة</li>
                    </ul>
                    
                    <h4>معلومات إضافية:</h4>
                    <ul>
                        <li><strong>وقت الاستجابة:</strong> 15-30 دقيقة</li>
                        <li><strong>التوفر:</strong> 24 ساعة / 7 أيام</li>
                        <li><strong>التغطية:</strong> جميع أنحاء {area_name}</li>
                        <li><strong>الدفع:</strong> نقدي وبطاقات ائتمان</li>
                    </ul>
                </div>
                
                <div class="service-pricing">
                    <h3>الأسعار</h3>
                    <div class="price-table">
                        <div class="price-item">
                            <span class="service-type">خدمة أساسية</span>
                            <span class="price">100-150 درهم</span>
                        </div>
                        <div class="price-item">
                            <span class="service-type">خدمة متقدمة</span>
                            <span class="price">150-250 درهم</span>
                        </div>
                        <div class="price-item">
                            <span class="service-type">خدمة طوارئ</span>
                            <span class="price">200-300 درهم</span>
                        </div>
                    </div>
                    
                    <p class="price-note">* الأسعار قابلة للتفاوض حسب نوع الخدمة والمسافة</p>
                </div>
            </div>
        </div>
    </section>

    <!-- FAQ Section -->
    <section class="faq-section">
        <div class="container">
            <h2 class="section-title">الأسئلة الشائعة</h2>
            
            <div class="faq-item">
                <h3>كم يستغرق وصول الفريق إلى {area_name}؟</h3>
                <p>عادة ما نصل خلال 15-30 دقيقة اعتماداً على موقعك الدقيق في {area_name} وحالة المرور.</p>
            </div>
            
            <div class="faq-item">
                <h3>هل الخدمة متوفرة 24 ساعة في {area_name}؟</h3>
                <p>نعم، نوفر خدمة {service_name} على مدار الساعة في {area_name} و{emirate_name}.</p>
            </div>
            
            <div class="faq-item">
                <h3>ما هي طرق الدفع المتاحة؟</h3>
                <p>نقبل الدفع النقدي وبطاقات الائتمان والدفع الإلكتروني.</p>
            </div>
        </div>
    </section>
    """
    
    title = f"{service_name} {area_name} - خدمة متخصصة"
    desc = f"{service_desc} في {area_name}، {emirate_name}. خدمة سريعة ومضمونة. اتصل 0588410700"
    keywords = f"{service_name} {area_name}, {' '.join(service_data['keywords'])}, {area_name}, {emirate_name}"
    
    return create_html_template(title, desc, keywords, content, f"services/{service_key}-{area_name.replace(' ', '-')}.html")

def generate_sitemap(pages):
    """Generate XML sitemap"""
    sitemap_content = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
    <url>
        <loc>https://yourwebsite.com/</loc>
        <lastmod>{}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>1.0</priority>
    </url>
'''.format(datetime.now().strftime('%Y-%m-%d'))
    
    for page in pages:
        sitemap_content += f'''    <url>
        <loc>https://yourwebsite.com/{page}</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>monthly</changefreq>
        <priority>0.8</priority>
    </url>
'''
    
    sitemap_content += '</urlset>'
    return sitemap_content

def generate_all_pages():
    """Generate all pages for the website"""
    print("بدء إنشاء صفحات موقع خدمات السيارات...")
    
    pages_created = []
    total_pages = 0
    
    # Create directories if they don't exist
    os.makedirs('emirates', exist_ok=True)
    os.makedirs('areas', exist_ok=True)
    os.makedirs('services', exist_ok=True)
    
    # Generate emirate pages
    for emirate_key, emirate_data in UAE_DATA.items():
        print(f"إنشاء صفحة إمارة {emirate_data['name']}...")
        
        # Create emirate page
        emirate_html = create_emirate_page(emirate_key, emirate_data)
        with open(f'emirates/{emirate_key}.html', 'w', encoding='utf-8') as f:
            f.write(emirate_html)
        pages_created.append(f'emirates/{emirate_key}.html')
        total_pages += 1
        
        # Create area pages for each emirate
        for area in emirate_data['areas']:
            area_filename = area.replace(' ', '-').replace('،', '').replace('.', '')
            
            # Create area page
            area_html = create_area_page(emirate_key, emirate_data['name'], area)
            with open(f'areas/{area_filename}.html', 'w', encoding='utf-8') as f:
                f.write(area_html)
            pages_created.append(f'areas/{area_filename}.html')
            total_pages += 1
            
            # Create service pages for each area
            for service_key, service_data in SERVICES.items():
                service_area_html = create_service_area_page(
                    service_key, service_data, emirate_key, 
                    emirate_data['name'], area
                )
                service_filename = f'{service_key}-{area_filename}'
                with open(f'services/{service_filename}.html', 'w', encoding='utf-8') as f:
                    f.write(service_area_html)
                pages_created.append(f'services/{service_filename}.html')
                total_pages += 1
    
    # Generate sitemap
    print("إنشاء خريطة الموقع...")
    sitemap = generate_sitemap(pages_created)
    with open('sitemap.xml', 'w', encoding='utf-8') as f:
        f.write(sitemap)
    
    # Create robots.txt
    print("إنشاء ملف robots.txt...")
    robots_txt = """User-agent: *
Allow: /

Sitemap: https://yourwebsite.com/sitemap.xml
"""
    with open('robots.txt', 'w', encoding='utf-8') as f:
        f.write(robots_txt)
    
    print(f"✅ تم إنشاء {total_pages} صفحة بنجاح!")
    print(f"📊 الإحصائيات:")
    print(f"   - صفحات الإمارات: {len(UAE_DATA)}")
    print(f"   - صفحات المناطق: {sum(len(data['areas']) for data in UAE_DATA.values())}")
    print(f"   - صفحات الخدمات: {total_pages - len(UAE_DATA) - sum(len(data['areas']) for data in UAE_DATA.values())}")
    print(f"📁 الملفات المنشأة:")
    print(f"   - صفحات HTML: {total_pages}")
    print(f"   - خريطة الموقع: sitemap.xml")
    print(f"   - ملف الروبوتات: robots.txt")

if __name__ == "__main__":
    generate_all_pages()