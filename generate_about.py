import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Salon Name] | {title} - About Us</title>
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- AOS CSS -->
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Lato:wght@300;400;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: {primary_color};
            --secondary: {secondary_color};
            --bg-color: {bg_color};
            --text-color: {text_color};
            --font-heading: 'Playfair Display', serif;
            --font-body: 'Lato', sans-serif;
            --card-bg: {card_bg};
        }}

        body {{ font-family: var(--font-body); color: var(--text-color); background-color: var(--bg-color); overflow-x: hidden; }}
        h1, h2, h3, h4, h5, h6 {{ font-family: var(--font-heading); color: var(--secondary); }}

        /* Skeleton Loading */
        #skeleton-loader {{ position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: var(--bg-color); z-index: 9999; display: flex; align-items: center; justify-content: center; transition: opacity 0.6s ease; }}
        .spinner {{ width: 50px; height: 50px; border: 3px solid rgba(0,0,0,0.1); border-radius: 50%; border-top-color: var(--primary); animation: spin 1s ease-in-out infinite; }}
        @keyframes spin {{ to {{ transform: rotate(360deg); }} }}

        /* Glassmorphism Navbar */
        .navbar-glass {{ background: {nav_bg}; backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-bottom: 1px solid rgba(255,255,255,0.05); transition: all 0.3s ease; z-index: 1000; }}
        .navbar-brand {{ font-family: var(--font-heading); font-size: 1.8rem; font-weight: 700; color: var(--secondary) !important; }}
        .nav-link {{ color: var(--secondary) !important; font-weight: 500; position: relative; margin: 0 10px; transition: color 0.3s ease; }}
        .nav-link::after {{ content: ''; position: absolute; width: 0; height: 2px; bottom: 0; left: 0; background-color: var(--primary); transition: width 0.3s ease; }}
        .nav-link:hover::after {{ width: 100%; }}

        /* Buttons */
        .btn-custom {{ background-color: var(--primary); color: {btn_text}; font-weight: 600; border-radius: 30px; padding: 10px 25px; border: 2px solid var(--primary); transition: all 0.3s ease; }}
        .btn-custom:hover {{ background-color: transparent; color: var(--primary); transform: scale(1.05); }}
        .btn-outline-custom {{ background-color: transparent; color: var(--secondary); font-weight: 600; border-radius: 30px; padding: 10px 25px; border: 2px solid var(--secondary); transition: all 0.3s ease; }}
        .btn-outline-custom:hover {{ background-color: var(--secondary); color: {btn_outline_hover_text}; transform: scale(1.05); }}

        /* Hero Section */
        .about-hero {{ padding: 180px 0 100px; background: {card_bg}; position: relative; overflow: hidden; text-align: center; }}
        .about-hero img {{ position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.15; z-index: 0; animation: slowZoom 20s infinite alternate; }}
        .about-hero-content {{ position: relative; z-index: 1; }}
        @keyframes slowZoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.1); }} }}
        
        .breadcrumb {{ justify-content: center; background: transparent; padding: 0; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; margin-bottom: 20px; }}
        .breadcrumb a {{ color: var(--primary); text-decoration: none; }}
        .breadcrumb-item.active {{ color: var(--secondary); }}

        /* Sections */
        section {{ padding: 100px 0; }}
        .section-title {{ position: relative; margin-bottom: 50px; text-align: center; }}
        .section-title h2 {{ font-size: 2.5rem; margin-bottom: 15px; }}
        .section-title .divider {{ width: 80px; height: 3px; background: var(--primary); margin: 0 auto; }}

        /* Salon Story */
        .story-img-wrapper {{ position: relative; border-radius: 15px; overflow: hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
        .story-img-wrapper img {{ width: 100%; transition: transform 0.5s; }}
        .story-img-wrapper:hover img {{ transform: scale(1.05); }}

        /* Mission & Vision */
        .mv-card {{ background: var(--card_bg); padding: 40px; border-radius: 15px; border: 1px solid rgba(0,0,0,0.05); transition: all 0.3s; height: 100%; text-align: center; }}
        .mv-card:hover {{ transform: translateY(-10px); box-shadow: 0 15px 30px rgba(0,0,0,0.1); }}
        .mv-icon {{ font-size: 3rem; color: var(--primary); margin-bottom: 20px; }}

        /* Why Choose Us */
        .feature-item {{ text-align: center; padding: 30px; transition: all 0.3s; border-radius: 12px; border: 1px solid transparent; height: 100%; }}
        .feature-item:hover {{ background: {card_bg}; border-color: rgba(0,0,0,0.05); transform: translateY(-5px); box-shadow: 0 10px 30px rgba(0,0,0,0.05); }}
        .feature-icon {{ width: 70px; height: 70px; background: var(--primary); color: {btn_text}; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; margin: 0 auto 20px; box-shadow: 0 10px 20px rgba(0,0,0,0.1); }}
        
        /* Stats Section */
        .stats-section {{ background: var(--secondary); color: {stats_text}; padding: 80px 0; text-align: center; }}
        .stat-item h3 {{ font-size: 3rem; color: var(--primary); margin-bottom: 5px; }}
        .stat-item p {{ font-weight: 600; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin: 0; opacity: 0.8; color: {stats_text}; }}

        /* Team Section */
        .team-card {{ border-radius: 15px; overflow: hidden; background: var(--card_bg); border: 1px solid rgba(0,0,0,0.05); transition: all 0.4s; height: 100%; }}
        .team-card:hover {{ transform: translateY(-10px); box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
        .team-img-wrapper {{ overflow: hidden; height: 350px; position: relative; }}
        .team-img-wrapper img {{ width: 100%; height: 100%; object-fit: cover; transition: transform 0.6s ease; }}
        .team-card:hover .team-img-wrapper img {{ transform: scale(1.1); }}
        .team-info {{ padding: 25px; text-align: center; }}
        .team-role {{ color: var(--primary); font-weight: 700; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 10px; display: block; }}
        .team-card h4 {{ margin-bottom: 10px; }}
        .team-desc {{ font-size: 0.9rem; color: {text_muted}; }}

        /* Interior Shower */
        .interior-item {{ border-radius: 12px; overflow: hidden; position: relative; margin-bottom: 30px; aspect-ratio: 4/3; }}
        .interior-item img {{ width: 100%; height: 100%; object-fit: cover; transition: 0.5s; }}
        .interior-overlay {{ position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,0.7), transparent); opacity: 0; transition: 0.3s; display: flex; align-items: flex-end; padding: 20px; }}
        .interior-item:hover .interior-overlay {{ opacity: 1; }}
        .interior-item:hover img {{ transform: scale(1.1); }}

        /* Products Showcase */
        .product-card {{ text-align: center; background: var(--card_bg); padding: 30px; border-radius: 15px; border: 1px solid rgba(0,0,0,0.05); height: 100%; }}
        .product-img {{ width: 100%; height: 200px; object-fit: contain; margin-bottom: 20px; }}

        /* Process Steps */
        .process-item {{ position: relative; padding: 30px; background: var(--card_bg); border-radius: 15px; margin-bottom: 30px; border-left: 4px solid var(--primary); }}
        .step-num {{ position: absolute; right: 20px; top: 20px; font-size: 3rem; font-weight: 900; opacity: 0.1; color: var(--primary); }}

        /* CTA Section */
        .cta-section {{ background: linear-gradient(135deg, {card_bg} 0%, var(--bg-color) 100%); padding: 100px 0; text-align: center; border-top: 1px solid rgba(0,0,0,0.05); }}

        /* Floating WhatsApp Button */
        .whatsapp-float {{ position: fixed; bottom: 30px; right: 30px; background-color: #25d366; color: #FFF !important; border-radius: 50%; width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; font-size: 30px; box-shadow: 2px 2px 10px rgba(0,0,0,0.2); z-index: 1001; animation: pulse-green 2s infinite; }}
        @keyframes pulse-green {{ 0% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0.7); }} 70% {{ box-shadow: 0 0 0 15px rgba(37, 211, 102, 0); }} 100% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0); }} }}

        /* Footer */
        footer {{ background: {footer_bg}; padding: 60px 0 20px; border-top: 1px solid rgba(0,0,0,0.05); }}

        /* Mobile Sticky Bar */
        .mobile-sticky-bar {{ position: fixed; bottom: 0; left: 0; width: 100%; background: var(--card_bg); padding: 10px; display: flex; box-shadow: 0 -2px 10px rgba(0,0,0,0.1); z-index: 1000; border-top: 1px solid rgba(0,0,0,0.05); }}
        .mobile-sticky-bar .btn {{ flex: 1; margin: 0 5px; }}
        @media (min-width: 768px) {{ .mobile-sticky-bar {{ display: none; }} }}

        .text-muted {{ color: {text_muted} !important; }}
    </style>
</head>
<body>

    <!-- Skeleton Loader -->
    <div id="skeleton-loader">
        <div class="spinner"></div>
    </div>

    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg fixed-top navbar-glass" id="navbar">
        <div class="container">
            <a class="navbar-brand" href="index.html">Salon Name.</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navLinks" style="border-color: var(--secondary); color: var(--secondary);">
                <i class="fa-solid fa-bars"></i>
            </button>
            <div class="collapse navbar-collapse" id="navLinks">
                <ul class="navbar-nav mx-auto">
                    <li class="nav-item"><a class="nav-link" href="{landing_page}">Home</a></li>
                    <li class="nav-item"><a class="nav-link" href="{services_page}">Services</a></li>
                    <li class="nav-item"><a class="nav-link active" href="{about_page}">About</a></li>
                    <li class="nav-item"><a class="nav-link" href="{gallery_page}">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link" href="{testimonials_page}">Testimonials</a></li>
                </ul>
                <a href="#book" class="btn btn-custom">Book Appointment</a>
            </div>
        </div>
    </nav>

    <!-- About Hero Section -->
    <section class="about-hero">
        <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=1600" alt="Salon Professional">
        <div class="container about-hero-content">
            <nav aria-label="breadcrumb" data-aos="fade-up">
                <ol class="breadcrumb">
                    <li class="breadcrumb-item"><a href="{landing_page}">Home</a></li>
                    <li class="breadcrumb-item active" aria-current="page">About Us</li>
                </ol>
            </nav>
            <h1 data-aos="fade-up" data-aos-delay="100">Crafting Beauty Experiences Since 2014</h1>
            <p class="text-muted mt-3 mx-auto" style="max-width: 600px;" data-aos="fade-up" data-aos-delay="200">Our journey is defined by a passion for excellence and a commitment to making every client feel their most beautiful self.</p>
        </div>
    </section>

    <!-- Salon Story Section -->
    <section id="story">
        <div class="container">
            <div class="row align-items-center">
                <div class="col-lg-6 mb-5 mb-lg-0" data-aos="fade-right">
                    <div class="story-img-wrapper">
                        <img src="https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Our Salon Story">
                    </div>
                </div>
                <div class="col-lg-6 ps-lg-5" data-aos="fade-left">
                    <div class="section-title text-start mb-4">
                        <h2 class="mb-0">Our Story</h2>
                        <div class="divider ms-0 mt-3"></div>
                    </div>
                    <p class="mb-4">Founded with a vision to redefine luxury beauty care, [Salon Name] began as a small boutique studio with a big heart. Over the past decade, we have grown into a premier destination for those seeking artistic excellence combined with a relaxing environment.</p>
                    <p class="mb-4">Our philosophy is simple: we believe that beauty is a personal journey. That's why we take the time to understand your unique needs and provide personalized transformations that enhance your natural features.</p>
                    <p>At [Salon Name], we don't just provide services; we create experiences. From the moment you walk through our doors, our mission is to provide you with ultimate relaxation and results that leave you feeling confident and refreshed.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Mission & Vision Section -->
    <section style="background-color: var(--card-bg);">
        <div class="container">
            <div class="row g-4">
                <div class="col-md-6" data-aos="fade-up">
                    <div class="mv-card">
                        <div class="mv-icon"><i class="fa-solid fa-gem"></i></div>
                        <h3>Our Mission</h3>
                        <p class="text-muted m-0">To deliver world-class beauty and wellness services using premium products and innovative techniques, ensuring every client leaves our salon feeling beautiful, confident, and pampered.</p>
                    </div>
                </div>
                <div class="col-md-6" data-aos="fade-up" data-aos-delay="100">
                    <div class="mv-card">
                        <div class="mv-icon"><i class="fa-solid fa-eye"></i></div>
                        <h3>Our Vision</h3>
                        <p class="text-muted m-0">To become the leading brand in the beauty industry, known for our artistic integrity, exceptional customer service, and dedication to enhancing the community's well-being through beauty.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Why Choose Us -->
    <section id="why-choose">
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>Why Choose Us</h2>
                <div class="divider"></div>
            </div>
            <div class="row g-4 mt-2">
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="0">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-user-tie"></i></div>
                        <h4>Expert Stylists</h4>
                        <p class="text-muted small">Our team consists of industry veterans with years of international experience.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="100">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-bottle-droplet"></i></div>
                        <h4>Premium Products</h4>
                        <p class="text-muted small">We exclusively use eco-friendly and industry-leading professional brands.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="200">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-shield-heart"></i></div>
                        <h4>Hygiene First</h4>
                        <p class="text-muted small">Strict sterilization protocols for tools and a clean, safe environment for all.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="300">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-wand-magic-sparkles"></i></div>
                        <h4>Personalized Care</h4>
                        <p class="text-muted small">Consultations before every service to ensure we meet your aesthetic goals.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="400">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-microchip"></i></div>
                        <h4>Modern Tech</h4>
                        <p class="text-muted small">State-of-the-art equipment for advanced skin and hair treatments.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="500">
                    <div class="feature-item">
                        <div class="feature-icon"><i class="fa-solid fa-face-smile-beam"></i></div>
                        <h4>Friendly Vibe</h4>
                        <p class="text-muted small">A welcoming atmosphere where you can relax and truly be yourself.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Animated Statistics Section -->
    <section class="stats-section">
        <div class="container">
            <div class="row">
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in">
                    <h3 class="counter" data-target="10">0</h3>
                    <p>Years Experience</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="100">
                    <h3 class="counter" data-target="3000">0</h3>
                    <p>Happy Clients</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="200">
                    <h3 class="counter" data-target="50">0</h3>
                    <p>Beauty Treatments</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="300">
                    <h3 class="counter" data-target="15">0</h3>
                    <p>Pro Stylists</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Meet Our Team Section -->
    <section id="team">
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>Meet Our Expert Team</h2>
                <div class="divider"></div>
            </div>
            <div class="row g-4 mt-2">
                <div class="col-lg-3 col-md-6" data-aos="fade-up">
                    <div class="team-card">
                        <div class="team-img-wrapper">
                            <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Senior Stylist">
                        </div>
                        <div class="team-info">
                            <span class="team-role">CEO & Master Stylist</span>
                            <h4>Elena Rose</h4>
                            <p class="team-desc">12 years of experience in luxury hair transformations and color artistry.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-3 col-md-6" data-aos="fade-up" data-aos-delay="100">
                    <div class="team-card">
                        <div class="team-img-wrapper">
                            <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Makeup Artist">
                        </div>
                        <div class="team-info">
                            <span class="team-role">Lead Makeup Artist</span>
                            <h4>Sofia Grace</h4>
                            <p class="team-desc">Specializing in bridal and HD makeup for commercial shoots and events.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-3 col-md-6" data-aos="fade-up" data-aos-delay="200">
                    <div class="team-card">
                        <div class="team-img-wrapper">
                            <img src="https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Therapist">
                        </div>
                        <div class="team-info">
                            <span class="team-role">Skin & Spa Expert</span>
                            <h4>Clara Moon</h4>
                            <p class="team-desc">Certified therapist focused on holistic skin rejuvenation and relaxation.</p>
                        </div>
                    </div>
                </div>
                <div class="col-lg-3 col-md-6" data-aos="fade-up" data-aos-delay="300">
                    <div class="team-card">
                        <div class="team-img-wrapper">
                            <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Nail Artist">
                        </div>
                        <div class="team-info">
                            <span class="team-role">Nail Art Director</span>
                            <h4>Bella Noir</h4>
                            <p class="team-desc">Creative artist pushing the boundaries of modern nail designs and care.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Salon Interior Showcase -->
    <section style="background-color: var(--card-bg);">
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>Our Sanctuary</h2>
                <div class="divider"></div>
            </div>
            <div class="row">
                <div class="col-md-4 mb-4" data-aos="zoom-in">
                    <div class="interior-item">
                        <img src="https://images.pexels.com/photos/973401/pexels-photo-973401.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Reception">
                        <div class="interior-overlay">
                            <h5 class="text-white m-0">Elegant Reception</h5>
                        </div>
                    </div>
                </div>
                <div class="col-md-4 mb-4" data-aos="zoom-in" data-aos-delay="100">
                    <div class="interior-item">
                        <img src="https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Styling Station">
                        <div class="interior-overlay">
                            <h5 class="text-white m-0">Premium Styling Stations</h5>
                        </div>
                    </div>
                </div>
                <div class="col-md-4 mb-4" data-aos="zoom-in" data-aos-delay="200">
                    <div class="interior-item">
                        <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Room">
                        <div class="interior-overlay">
                            <h5 class="text-white m-0">Peaceful Spa Rooms</h5>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Beauty Products Section -->
    <section>
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>The Products We Trust</h2>
                <div class="divider"></div>
            </div>
            <div class="row g-4 mt-2">
                <div class="col-lg-4 col-md-6" data-aos="fade-up">
                    <div class="product-card">
                        <img src="https://images.pexels.com/photos/7262491/pexels-photo-7262491.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Organic Hair Care" class="product-img">
                        <h4>Organic Hair Elixirs</h4>
                        <p class="text-muted small">Deeply nourishing botanical oils for lustrous, healthy hair.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="100">
                    <div class="product-card">
                        <img src="https://images.pexels.com/photos/4041391/pexels-photo-4041391.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Skin Care" class="product-img">
                        <h4>Clinical Skin Serums</h4>
                        <p class="text-muted small">Advanced dermatological solutions for radiant and youthful skin.</p>
                    </div>
                </div>
                <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="200">
                    <div class="product-card">
                        <img src="https://images.pexels.com/photos/4465830/pexels-photo-4465830.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Oils" class="product-img">
                        <h4>Essential Spa Oils</h4>
                        <p class="text-muted small">Pure aromatherapy oils harvested from sustainable organic farms.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Salon Experience Process -->
    <section style="background-color: var(--card-bg);">
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>Your Experience Journey</h2>
                <div class="divider"></div>
            </div>
            <div class="row mt-5">
                <div class="col-md-3" data-aos="fade-up" data-aos-delay="0">
                    <div class="process-item">
                        <span class="step-num">01</span>
                        <h5>Consultation</h5>
                        <p class="text-muted small m-0">We discuss your goals and examine skin/hair health.</p>
                    </div>
                </div>
                <div class="col-md-3" data-aos="fade-up" data-aos-delay="100">
                    <div class="process-item">
                        <span class="step-num">02</span>
                        <h5>Personalization</h5>
                        <p class="text-muted small m-0">A tailored treatment plan is created just for you.</p>
                    </div>
                </div>
                <div class="col-md-3" data-aos="fade-up" data-aos-delay="200">
                    <div class="process-item">
                        <span class="step-num">03</span>
                        <h5>Relaxation</h5>
                        <p class="text-muted small m-0">Sit back and enjoy our premium pampered experience.</p>
                    </div>
                </div>
                <div class="col-md-3" data-aos="fade-up" data-aos-delay="300">
                    <div class="process-item">
                        <span class="step-num">04</span>
                        <h5>Stunning Results</h5>
                        <p class="text-muted small m-0">Walk out with a beautiful transformation and glow.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section" id="book">
        <div class="container" data-aos="zoom-in">
            <h2>Ready to Experience Luxury Beauty Care?</h2>
            <p class="text-muted mt-3 mb-5 mx-auto" style="max-width: 600px;">Book your appointment today and join our community of satisfied clients who trust us with their beauty.</p>
            <div class="d-flex justify-content-center flex-wrap gap-3">
                <a href="#" class="btn btn-custom btn-lg"><i class="fa-regular fa-calendar-check me-2"></i>Book Online</a>
                <a href="#" class="btn btn-outline-custom btn-lg"><i class="fa-solid fa-phone me-2"></i>Call Now</a>
                <a href="#" class="btn btn-lg" style="background: #25d366; color: white; border-radius: 30px; font-weight: 600;"><i class="fa-brands fa-whatsapp me-2"></i>WhatsApp Chat</a>
            </div>
        </div>
    </section>

    <!-- Footer -->
    <footer class="text-center text-lg-start">
        <div class="container">
            <div class="row pt-4 pb-3">
                <div class="col-lg-4 mb-4">
                    <a class="navbar-brand mb-3 d-block" href="{landing_page}">Salon Name.</a>
                    <p class="text-muted">Expert styling, premium care.</p>
                    <div class="mt-3">
                        <a href="#" class="me-3 fs-4 hover-primary" style="color: var(--secondary)"><i class="fa-brands fa-instagram"></i></a>
                        <a href="#" class="me-3 fs-4 hover-primary" style="color: var(--secondary)"><i class="fa-brands fa-facebook"></i></a>
                    </div>
                </div>
                <div class="col-lg-4 mb-4">
                    <h5>Contact Info</h5>
                    <ul class="list-unstyled text-muted mt-3">
                        <li class="mb-2"><i class="fa-solid fa-location-dot me-2"></i> 123 Beauty Ave, City, State</li>
                        <li class="mb-2"><i class="fa-solid fa-phone me-2"></i> +1 234 567 8900</li>
                        <li class="mb-2"><i class="fa-solid fa-clock me-2"></i> Mon-Sat: 9AM - 8PM</li>
                    </ul>
                </div>
                <div class="col-lg-4 mb-4">
                    <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3151.83543450937!2d144.95373531590412!3d-37.81732767975195!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x6ad65d4c2b349649%3A0xb6899234e561db11!2sEnvato!5e0!3m2!1sen!2sau!4v1580287515096!5m2!1sen!2sau" width="100%" height="150" style="border:0; border-radius: 10px;" allowfullscreen="" loading="lazy"></iframe>
                </div>
            </div>
            <div class="text-center pt-3 border-top text-muted small">
                &copy; 2024 Salon Name. All rights reserved.
            </div>
        </div>
    </footer>

    <!-- Floating WhatsApp -->
    <a href="https://wa.me/12345678900" class="whatsapp-float" target="_blank">
        <i class="fa-brands fa-whatsapp"></i>
    </a>

    <!-- Mobile Sticky Bar -->
    <div class="mobile-sticky-bar">
        <button class="btn btn-outline-custom"><i class="fa-solid fa-phone me-1"></i> Call</button>
        <button class="btn btn-custom"><i class="fa-regular fa-calendar-check me-1"></i> Book</button>
    </div>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        AOS.init({{ once: true, offset: 50, duration: 800 }});

        // Skeleton Loader
        window.addEventListener('load', () => {{
            const loader = document.getElementById('skeleton-loader');
            loader.style.opacity = '0';
            setTimeout(() => loader.style.display = 'none', 600);
        }});

        // Navbar Scroll
        window.addEventListener('scroll', () => {{
            const nav = document.getElementById('navbar');
            if(window.scrollY > 50) {{
                nav.style.background = '{nav_bg_scroll}';
                nav.style.boxShadow = '0 5px 15px rgba(0,0,0,0.05)';
            }} else {{
                nav.style.background = '{nav_bg}';
                nav.style.boxShadow = 'none';
            }}
        }});

        // Counter Animation
        const counters = document.querySelectorAll('.counter');
        const speed = 200;
        let started = false;

        const animateCounters = () => {{
            counters.forEach(counter => {{
                const target = +counter.getAttribute('data-target');
                const count = +counter.innerText;
                const inc = target / speed;

                if (count < target) {{
                    counter.innerText = Math.ceil(count + inc);
                    setTimeout(() => animateCounters(), 10);
                }} else {{
                    counter.innerText = target + '+';
                }}
            }});
        }};

        window.addEventListener('scroll', () => {{
            const statsSection = document.querySelector('.stats-section');
            if(statsSection && window.scrollY > (statsSection.offsetTop - window.innerHeight + 100) && !started) {{
                animateCounters();
                started = true;
            }}
        }});
    </script>
</body>
</html>"""

mockups = [
    {
        "filename": "demo1.html",
        "title": "Minimal & Elegant",
        "primary_color": "#f4d0cf", 
        "secondary_color": "#333333", 
        "bg_color": "#ffffff",
        "text_color": "#4a4a4a",
        "card_bg": "#fafafa",
        "footer_bg": "#fafafa",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#333333",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#6c757d",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo2.html",
        "title": "Luxury Spa",
        "primary_color": "#d4af37", 
        "secondary_color": "#f8f9fa", 
        "bg_color": "#121212", 
        "text_color": "#cfcfcf",
        "card_bg": "#1e1e1e",
        "footer_bg": "#1a1a1a",
        "nav_bg": "rgba(18, 18, 18, 0.8)",
        "nav_bg_scroll": "rgba(18, 18, 18, 0.98)",
        "btn_text": "#121212",
        "btn_outline_hover_text": "#121212",
        "text_muted": "#aaaaaa",
        "stats_text": "#121212"
    },
    {
        "filename": "demo3.html",
        "title": "Friendly Local Salon",
        "primary_color": "#ffb6b9",
        "secondary_color": "#2c3e50",
        "bg_color": "#fdf7f2",
        "text_color": "#5d4037",
        "card_bg": "#ffffff",
        "footer_bg": "#f9ece4",
        "nav_bg": "rgba(253, 247, 242, 0.8)",
        "nav_bg_scroll": "rgba(253, 247, 242, 0.95)",
        "btn_text": "#2c3e50",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#795548",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo4.html",
        "title": "Modern Beauty Studio",
        "primary_color": "#e83e8c",
        "secondary_color": "#212529",
        "bg_color": "#ffffff",
        "text_color": "#495057",
        "card_bg": "#f8f9fa",
        "footer_bg": "#f8f9fa",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#6c757d",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo5.html",
        "title": "Rustic Organic Spa",
        "primary_color": "#8f9779",
        "secondary_color": "#4a4036",
        "bg_color": "#f4f1ea",
        "text_color": "#5c544d",
        "card_bg": "#ffffff",
        "footer_bg": "#e9e5db",
        "nav_bg": "rgba(244, 241, 234, 0.8)",
        "nav_bg_scroll": "rgba(244, 241, 234, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#8b7e74",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo6.html",
        "title": "Chic Hair Salon",
        "primary_color": "#d5b48e",
        "secondary_color": "#111111",
        "bg_color": "#faf9f6",
        "text_color": "#333333",
        "card_bg": "#ffffff",
        "footer_bg": "#f0ebe1",
        "nav_bg": "rgba(250, 249, 246, 0.8)",
        "nav_bg_scroll": "rgba(250, 249, 246, 0.95)",
        "btn_text": "#111111",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#666666",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo7.html",
        "title": "Bold Barber Shop",
        "primary_color": "#dc3545",
        "secondary_color": "#ffffff",
        "bg_color": "#111111",
        "text_color": "#dddddd",
        "card_bg": "#1a1a1a",
        "footer_bg": "#0a0a0a",
        "nav_bg": "rgba(17, 17, 17, 0.8)",
        "nav_bg_scroll": "rgba(17, 17, 17, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#111111",
        "text_muted": "#999999",
        "stats_text": "#111111"
    },
    {
        "filename": "demo8.html",
        "title": "Organic Wellness Spa",
        "primary_color": "#a8d5ba",
        "secondary_color": "#2c5f2d",
        "bg_color": "#fcfdfc",
        "text_color": "#4a5d4e",
        "card_bg": "#f4f8f5",
        "footer_bg": "#e9f2eb",
        "nav_bg": "rgba(252, 253, 252, 0.8)",
        "nav_bg_scroll": "rgba(252, 253, 252, 0.95)",
        "btn_text": "#2c5f2d",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#6b806f",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo9.html",
        "title": "Trendy Nail Bar",
        "primary_color": "#00f2fe",
        "secondary_color": "#1f1c2c",
        "bg_color": "#f4f4f8",
        "text_color": "#333333",
        "card_bg": "#ffffff",
        "footer_bg": "#ebebef",
        "nav_bg": "rgba(244, 244, 248, 0.8)",
        "nav_bg_scroll": "rgba(244, 244, 248, 0.95)",
        "btn_text": "#1f1c2c",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#777777",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo10.html",
        "title": "Family Beauty Salon",
        "primary_color": "#ffca28",
        "secondary_color": "#3e2723",
        "bg_color": "#fffdf7",
        "text_color": "#5d4037",
        "card_bg": "#ffffff",
        "footer_bg": "#fdf7e3",
        "nav_bg": "rgba(255, 253, 247, 0.8)",
        "nav_bg_scroll": "rgba(255, 253, 247, 0.95)",
        "btn_text": "#3e2723",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#8d6e63",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo11.html",
        "title": "Bridal Makeup Studio",
        "primary_color": "#9c27b0",
        "secondary_color": "#343a40",
        "bg_color": "#fcf8fd",
        "text_color": "#495057",
        "card_bg": "#ffffff",
        "footer_bg": "#f5eaf8",
        "nav_bg": "rgba(252, 248, 253, 0.8)",
        "nav_bg_scroll": "rgba(252, 248, 253, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#868e96",
        "stats_text": "#ffffff"
    },
    {
        "filename": "demo12.html",
        "title": "Creative Beauty Lab",
        "primary_color": "#ff007f",
        "secondary_color": "#000000",
        "bg_color": "#ffffff",
        "text_color": "#333333",
        "card_bg": "#f8f9fa",
        "footer_bg": "#f1f3f5",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "text_muted": "#6c757d",
        "stats_text": "#ffffff"
    }
]

for i, m in enumerate(mockups):
    m["landing_page"] = m["filename"]
    m["services_page"] = f"services{i+1}.html"
    m["gallery_page"] = f"gallery{i+1}.html"
    m["about_page"] = f"about{i+1}.html"
    m["testimonials_page"] = f"testimonials{i+1}.html"
    
    content = template.format(**m)
    with open(m["about_page"], "w") as f:
        f.write(content)
    print(f"Generated {m['about_page']}")
