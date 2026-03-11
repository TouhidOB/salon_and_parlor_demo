import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Salon Name] | {title}</title>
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
            --hero-overlay: {hero_overlay};
        }}

        body {{ font-family: var(--font-body); color: var(--text-color); background-color: var(--bg-color); overflow-x: hidden; }}
        h1, h2, h3, h4, h5, h6 {{ font-family: var(--font-heading); color: var(--secondary); }}

        /* Skeleton Loading */
        #skeleton-loader {{ position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: var(--bg-color); z-index: 9999; display: flex; align-items: center; justify-content: center; transition: opacity 0.6s ease; }}
        .spinner {{ width: 50px; height: 50px; border: 3px solid rgba(0,0,0,0.1); border-radius: 50%; border-top-color: var(--primary); animation: spin 1s ease-in-out infinite; }}
        @keyframes spin {{ to {{ transform: rotate(360deg); }} }}

        /* Glassmorphism Navbar */
        .navbar-glass {{ background: {nav_bg}; backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-bottom: 1px solid rgba(255,255,255,0.05); transition: all 0.3s ease; }}
        .navbar-brand {{ font-family: var(--font-heading); font-size: 1.8rem; font-weight: 700; color: var(--secondary) !important; }}
        .nav-link {{ color: var(--secondary) !important; font-weight: 500; position: relative; margin: 0 10px; transition: color 0.3s ease; }}
        .nav-link::after {{ content: ''; position: absolute; width: 0; height: 2px; bottom: 0; left: 0; background-color: var(--primary); transition: width 0.3s ease; }}
        .nav-link:hover::after {{ width: 100%; }}

        /* Buttons */
        .btn-custom {{ background-color: var(--primary); color: {btn_text}; font-weight: 600; border-radius: 30px; padding: 10px 25px; border: 2px solid var(--primary); transition: all 0.3s ease; }}
        .btn-custom:hover {{ background-color: transparent; color: var(--primary); transform: scale(1.05); }}
        .btn-outline-custom {{ background-color: transparent; color: var(--secondary); font-weight: 600; border-radius: 30px; padding: 10px 25px; border: 2px solid var(--secondary); transition: all 0.3s ease; }}
        .btn-outline-custom:hover {{ background-color: var(--secondary); color: {btn_outline_hover_text}; transform: scale(1.05); }}

        /* Hero Parallax */
        .hero {{ height: 100vh; display: flex; align-items: center; position: relative; overflow: hidden; background: var(--bg-color); color: var(--secondary); }}
        .hero-bg {{ position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: 0; }}
        .hero-bg::after {{ content: ''; position: absolute; top:0; left:0; width:100%; height:100%; background: var(--hero-overlay); z-index: 1; }}
        .hero-img-container {{ position: absolute; {hero_img_style}; height: 100%; overflow: hidden; z-index: 0; }}
        .hero-img {{ width: 100%; height: 100%; object-fit: cover; animation: slowZoom 20s infinite alternate; }}
        @keyframes slowZoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.1); }} }}
        .hero-content {{ position: relative; z-index: 2; }}
        .hero h1 {{ font-size: 4rem; font-weight: 700; margin-bottom: 20px; color: var(--secondary); text-shadow: {text_shadow}; }}
        .hero p {{ font-size: 1.2rem; margin-bottom: 30px; color: var(--text-color); text-shadow: {text_shadow_p}; }}

        @media (max-width: 991px) {{
            .hero {{ text-align: center; justify-content: center; }}
            .hero-img-container {{ width: 100%; right: 0; opacity: 0.3; }}
            .hero h1 {{ font-size: 3rem; }}
        }}

        /* Services 3D Hover Cards */
        .service-card {{ background: {card_bg}; border-radius: 15px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.08); transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); margin-bottom: 30px; height: 100%; border: 1px solid rgba(255,255,255,0.1); }}
        .service-card:hover {{ transform: translateY(-10px) rotateX(2deg) rotateY(-2deg); box-shadow: 0 20px 40px rgba(0,0,0,0.15); }}
        .service-img-wrapper {{ overflow: hidden; height: 250px; position: relative; }}
        .service-img-wrapper::after {{ content: ''; position: absolute; top:0; left:0; width:100%; height:100%; background: linear-gradient(to top, rgba(0,0,0,0.3), transparent); transition: opacity 0.3s; opacity: 0; }}
        .service-card:hover .service-img-wrapper::after {{ opacity: 1; }}
        .service-card img {{ width: 100%; height: 100%; object-fit: cover; transition: transform 0.5s ease; }}
        .service-card:hover img {{ transform: scale(1.1); }}
        .service-card-body {{ padding: 25px; }}
        .service-price {{ color: var(--primary); font-weight: 700; font-size: 1.2rem; float: right; }}

        /* Filter Buttons */
        .filter-btn {{ background: transparent; border: 1px solid var(--secondary); padding: 8px 20px; border-radius: 20px; margin: 0 5px 10px 0; color: var(--secondary); transition: all 0.3s; }}
        .filter-btn.active, .filter-btn:hover {{ background: var(--primary); border-color: var(--primary); color: {btn_text}; }}

        /* Counters & Features */
        .stat-item h3 {{ font-size: 3rem; color: var(--primary); }}
        .feature-icon {{ font-size: 2.5rem; color: var(--primary); margin-bottom: 15px; transition: transform 0.3s; }}
        .feature-box:hover .feature-icon {{ transform: scale(1.2) translateY(-5px); }}

        /* Gallery */
        .gallery-item {{ overflow: hidden; border-radius: 10px; margin-bottom: 24px; position: relative; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }}
        .gallery-item img {{ width: 100%; height: 300px; object-fit: cover; transition: transform 0.5s ease; }}
        .gallery-overlay {{ position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: linear-gradient(to top, var(--primary), transparent); opacity: 0; transition: opacity 0.3s ease; display: flex; align-items: flex-end; padding: 20px; }}
        .gallery-overlay i {{ color: {btn_text}; font-size: 1.5rem; }}
        .gallery-item:hover img {{ transform: scale(1.1); }}
        .gallery-item:hover .gallery-overlay {{ opacity: 0.8; }}

        /* Testimonials */
        .testimonial-card {{ background: {card_bg}; padding: 30px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); transition: transform 0.3s; border: 1px solid rgba(255,255,255,0.05); }}
        .testimonial-card:hover {{ transform: scale(1.03); }}
        .client-img {{ width: 70px; height: 70px; border-radius: 50%; object-fit: cover; border: 3px solid var(--primary); }}
        .text-muted {{ color: {text_muted} !important; }}

        /* Call to Action */
        .cta-section {{ background-color: var(--secondary); color: {cta_text}; padding: 80px 0; position: relative; }}
        .cta-section h2 {{ color: {cta_text}; }}
        
        /* Floating Buttons */
        .whatsapp-float {{ position: fixed; bottom: 30px; right: 30px; background-color: #25d366; color: #FFF !important; border-radius: 50%; width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; font-size: 30px; box-shadow: 2px 2px 10px rgba(0,0,0,0.2); z-index: 1000; animation: pulse-green 2s infinite; transition: transform 0.3s; }}
        .whatsapp-float:hover {{ transform: scale(1.1); }}
        @keyframes pulse-green {{ 0% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0.7); }} 70% {{ box-shadow: 0 0 0 15px rgba(37, 211, 102, 0); }} 100% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0); }} }}

        /* Mobile Sticky Bar */
        .mobile-sticky-bar {{ position: fixed; bottom: 0; left: 0; width: 100%; background: {card_bg}; box-shadow: 0 -2px 10px rgba(0,0,0,0.1); display: flex; z-index: 999; padding: 10px; border-top: 1px solid rgba(255,255,255,0.05); }}
        .mobile-sticky-bar .btn {{ flex: 1; margin: 0 5px; }}
        @media (min-width: 768px) {{ .mobile-sticky-bar {{ display: none; }} }}
        
        /* Sections */
        section {{ padding: 100px 0; }}
        .divider {{ height: 2px; width: 80px; background-color: var(--primary); margin: 20px auto; }}
        .divider-left {{ height: 2px; width: 60px; background-color: var(--primary); margin: 20px 0; }}
        
        footer {{ background: {footer_bg}; padding: 60px 0 20px; border-top: 1px solid rgba(0,0,0,0.05); color: {text_color}; }}
        footer h5 {{ color: var(--secondary); }}
        .hover-primary:hover {{ color: var(--primary) !important; }}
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
            <a class="navbar-brand" href="#">Salon Name.</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navLinks" style="border-color: var(--secondary); color: var(--secondary);">
                <i class="fa-solid fa-bars"></i>
            </button>
            <div class="collapse navbar-collapse" id="navLinks">
                <ul class="navbar-nav mx-auto">
                    <li class="nav-item"><a class="nav-link" href="{filename}">Home</a></li>
                    <li class="nav-item"><a class="nav-link" href="services{idx}.html">Services</a></li>
                    <li class="nav-item"><a class="nav-link" href="about{idx}.html">About</a></li>
                    <li class="nav-item"><a class="nav-link" href="gallery{idx}.html">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link" href="testimonials{idx}.html">Testimonials</a></li>
                </ul>
                <a href="#book" class="btn btn-custom">Book Appointment</a>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section id="home" class="hero">
        <div class="hero-bg"></div>
        <div class="hero-img-container">
            <img src="{hero_image}" alt="Beauty Salon" class="hero-img">
        </div>
        <div class="container hero-content">
            <div class="row">
                <div class="{hero_text_col}">
                    <h1 data-aos="fade-up" data-aos-duration="1000">{hero_headline}</h1>
                    <p data-aos="fade-up" data-aos-duration="1200" data-aos-delay="200">Experience premium beauty services from expert stylists. Relax, refresh, and redefine your style in our luxurious environment.</p>
                    <div data-aos="fade-up" data-aos-duration="1200" data-aos-delay="400">
                        <a href="#book" class="btn btn-custom me-3"><i class="fa-regular fa-calendar-check me-2"></i>Book Now</a>
                        <a href="services{idx}.html" class="btn btn-outline-custom">View Services</a>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Features Section -->
    <section style="background-color: {card_bg};" id="features">
        <div class="container">
            <div class="row text-center">
                <div class="col-md-3 col-sm-6 mb-4 feature-box" data-aos="fade-up" data-aos-delay="0">
                    <i class="fa-solid fa-scissors feature-icon"></i>
                    <h4>Expert Stylists</h4>
                    <p class="text-muted text-sm">Highly trained professionals.</p>
                </div>
                <div class="col-md-3 col-sm-6 mb-4 feature-box" data-aos="fade-up" data-aos-delay="100">
                    <i class="fa-solid fa-leaf feature-icon"></i>
                    <h4>Premium Products</h4>
                    <p class="text-muted text-sm">Top-tier expert selections.</p>
                </div>
                <div class="col-md-3 col-sm-6 mb-4 feature-box" data-aos="fade-up" data-aos-delay="200">
                    <i class="fa-solid fa-sparkles feature-icon"></i>
                    <h4>Hygienic Environment</h4>
                    <p class="text-muted text-sm">Strict safety and sanitation.</p>
                </div>
                <div class="col-md-3 col-sm-6 mb-4 feature-box" data-aos="fade-up" data-aos-delay="300">
                    <i class="fa-regular fa-face-smile feature-icon"></i>
                    <h4>Personalized Care</h4>
                    <p class="text-muted text-sm">Tailored to your unique beauty.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Services Section -->
    <section id="services">
        <div class="container">
            <div class="text-center mb-5" data-aos="fade-up">
                <h2>Our Popular Services</h2>
                <div class="divider"></div>
                <p>Curated treatments for the ultimate beauty experience.</p>
                
                <div class="mt-4" id="service-filters">
                    <button class="filter-btn active" data-filter="all">All</button>
                    <button class="filter-btn" data-filter="hair">Hair</button>
                    <button class="filter-btn" data-filter="spa">Spa</button>
                    <button class="filter-btn" data-filter="makeup">Makeup</button>
                    <button class="filter-btn" data-filter="nails">Nails</button>
                </div>
            </div>

            <div class="row">
                <!-- Service 1 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="hair" data-aos="fade-up" data-aos-delay="100">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hair Styling">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$80+</span>
                            <h4>Signature Hair Styling</h4>
                            <p class="text-muted">Includes consultation, wash, precision cut, and blowout.</p>
                        </div>
                    </div>
                </div>
                <!-- Service 2 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="spa" data-aos="fade-up" data-aos-delay="200">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Facial Treatment">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$120</span>
                            <h4>Rejuvenating Facial</h4>
                            <p class="text-muted">Deep cleansing, exfoliation, mask, and soothing massage.</p>
                        </div>
                    </div>
                </div>
                <!-- Service 3 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="makeup" data-aos="fade-up" data-aos-delay="300">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Bridal Makeup">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$200+</span>
                            <h4>Premium Makeup</h4>
                            <p class="text-muted">Flawless, long-lasting HD makeup for any special event.</p>
                        </div>
                    </div>
                </div>
                <!-- Service 4 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="hair" data-aos="fade-up" data-aos-delay="100">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hair Color">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$150+</span>
                            <h4>Custom Hair Coloring</h4>
                            <p class="text-muted">Balayage, highlights, or full color transformations.</p>
                        </div>
                    </div>
                </div>
                <!-- Service 5 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="nails" data-aos="fade-up" data-aos-delay="200">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Nail Art">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$45+</span>
                            <h4>Luxury Manicure</h4>
                            <p class="text-muted">Nail shaping, cuticle care, massage, and premium polish.</p>
                        </div>
                    </div>
                </div>
                <!-- Service 6 -->
                <div class="col-lg-4 col-md-6 service-item" data-category="spa" data-aos="fade-up" data-aos-delay="300">
                    <div class="service-card">
                        <div class="service-img-wrapper">
                            <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Massage">
                        </div>
                        <div class="service-card-body">
                            <span class="service-price">$100+</span>
                            <h4>Relaxation Massage</h4>
                            <p class="text-muted">Full body Swedish massage to relieve tension and stress.</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- About & Stats Section -->
    <section style="background-color: {card_bg};" id="about">
        <div class="container">
            <div class="row align-items-center">
                <div class="col-lg-6 mb-4 mb-lg-0" data-aos="fade-right">
                    <img src="https://images.pexels.com/photos/973401/pexels-photo-973401.jpeg?auto=compress&cs=tinysrgb&w=800" class="img-fluid rounded shadow" alt="Salon Interior">
                </div>
                <div class="col-lg-6 px-lg-5" data-aos="fade-left">
                    <h2>About Our Salon</h2>
                    <div class="divider-left"></div>
                    <p>With over a decade of experience, we bring a touch of elegance to everything we do. Our salon is trusted by local customers for maintaining the highest hygiene & safety standards alongside utilizing premium beauty products.</p>
                    <p>Whether you're looking for a simple trim or a complete makeover, our expert stylists are here to pamper you.</p>
                    
                    <div class="row mt-5 text-center">
                        <div class="col-4 stat-item">
                            <h3 class="counter" data-target="10">0</h3>
                            <p class="text-muted">Years Navigating Beauty</p>
                        </div>
                        <div class="col-4 stat-item">
                            <h3 class="counter" data-target="3000">0</h3>
                            <p class="text-muted">Happy Clients</p>
                        </div>
                        <div class="col-4 stat-item">
                            <h3 class="counter" data-target="50">0</h3>
                            <p class="text-muted">Premium Treatments</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Gallery Section -->
    <section id="gallery">
        <div class="container">
            <div class="text-center mb-5" data-aos="fade-up">
                <h2>Our Gallery</h2>
                <div class="divider"></div>
            </div>
            <div class="row">
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="100">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Manicure">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="200">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hair Color">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="300">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Relax">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="100">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Makeup">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="200">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Haircut">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
                <div class="col-md-4 col-sm-6" data-aos="zoom-in" data-aos-delay="300">
                    <div class="gallery-item">
                        <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Facial">
                        <div class="gallery-overlay"><i class="fa-solid fa-camera"></i></div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Testimonials -->
    <section style="background-color: {card_bg};" id="testimonials">
        <div class="container">
            <div class="text-center mb-5" data-aos="fade-up">
                <h2>Client Love</h2>
                <div class="divider"></div>
            </div>
            <div class="row">
                <div class="col-md-4 mb-4" data-aos="fade-up" data-aos-delay="100">
                    <div class="testimonial-card text-center">
                        <img src="https://images.pexels.com/photos/415829/pexels-photo-415829.jpeg?auto=compress&cs=tinysrgb&w=200" alt="Client" class="client-img mb-3">
                        <div class="text-warning mb-2">
                            <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                        </div>
                        <p class="text-muted">"Absolutely wonderful! The stylists really listen to what you want. I left feeling like a million bucks."</p>
                        <h6 class="mt-3">- Sarah J.</h6>
                    </div>
                </div>
                <div class="col-md-4 mb-4" data-aos="fade-up" data-aos-delay="200">
                    <div class="testimonial-card text-center">
                        <img src="https://images.pexels.com/photos/774909/pexels-photo-774909.jpeg?auto=compress&cs=tinysrgb&w=200" alt="Client" class="client-img mb-3">
                        <div class="text-warning mb-2">
                            <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                        </div>
                        <p class="text-muted">"The facial treatment was so relaxing. Beautiful environment and highly professional staff."</p>
                        <h6 class="mt-3">- Emily R.</h6>
                    </div>
                </div>
                <div class="col-md-4 mb-4" data-aos="fade-up" data-aos-delay="300">
                    <div class="testimonial-card text-center">
                        <img src="https://images.pexels.com/photos/1239291/pexels-photo-1239291.jpeg?auto=compress&cs=tinysrgb&w=200" alt="Client" class="client-img mb-3">
                        <div class="text-warning mb-2">
                            <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star-half-stroke"></i>
                        </div>
                        <p class="text-muted">"Best haircut I've had in years. They use top-tier products that made my hair so soft."</p>
                        <h6 class="mt-3">- Jessica T.</h6>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section text-center" id="book">
        <div class="container" data-aos="zoom-in">
            <h2 class="mb-4">Ready to Enhance Your Beauty?</h2>
            <p class="mb-5" style="color: {cta_text}; opacity: 0.9;">Book your appointment today and step into a world of elegance.</p>
            <a href="#" class="btn btn-custom btn-lg me-sm-3 mb-3">Book Appointment</a>
            <a href="#" class="btn btn-outline-light btn-lg mb-3" style="color: {cta_text}; border-color: {cta_text};"><i class="fa-brands fa-whatsapp me-2"></i>WhatsApp Us</a>
        </div>
    </section>

    <!-- Footer -->
    <footer>
        <div class="container">
            <div class="row pt-4 pb-3">
                <div class="col-lg-4 mb-4">
                    <a class="navbar-brand mb-3 d-block" href="#">Salon Name.</a>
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
                    <h5>Quick Appt Request</h5>
                    <form class="mt-3">
                        <input type="text" class="form-control mb-2" placeholder="Your Name" required>
                        <input type="tel" class="form-control mb-2" placeholder="Phone Number" required>
                        <button class="btn btn-custom w-100" type="button">Request Callback</button>
                    </form>
                </div>
            </div>
            <div class="text-center pt-3 border-top text-muted small">
                &copy; 2024 Salon Name. All rights reserved.
            </div>
        </div>
    </footer>

    <!-- Floating Buttons -->
    <a href="https://wa.me/12345678900" class="whatsapp-float" target="_blank" title="Chat on WhatsApp">
        <i class="fa-brands fa-whatsapp"></i>
    </a>

    <div class="mobile-sticky-bar">
        <button class="btn btn-outline-custom"><i class="fa-solid fa-phone me-1"></i> Call</button>
        <button class="btn btn-custom"><i class="fa-regular fa-calendar-check me-1"></i> Book</button>
    </div>

    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        // Init AOS
        AOS.init({{ once: true, offset: 50 }});

        // Skeleton Loader
        window.addEventListener('load', () => {{
            const loader = document.getElementById('skeleton-loader');
            loader.style.opacity = '0';
            setTimeout(() => loader.style.display = 'none', 600);
        }});

        // Sticky Navbar Glass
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

        // Filter Services
        const filterBtns = document.querySelectorAll('.filter-btn');
        const serviceItems = document.querySelectorAll('.service-item');

        filterBtns.forEach(btn => {{
            btn.addEventListener('click', () => {{
                // remove active
                filterBtns.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                const filter = btn.getAttribute('data-filter');
                serviceItems.forEach(item => {{
                    if(filter === 'all' || item.getAttribute('data-category') === filter) {{
                        item.style.display = 'block';
                        setTimeout(()=> {{ item.style.opacity = '1'; item.style.transform='scale(1)';}}, 50);
                    }} else {{
                        item.style.opacity = '0';
                        item.style.transform='scale(0.8)';
                        setTimeout(()=> {{ item.style.display = 'none'; }}, 300);
                    }}
                }});
            }});
        }});

        // Animated Counter
        const counters = document.querySelectorAll('.counter');
        const speed = 200; 

        const animateCounters = () => {{
            counters.forEach(counter => {{
                const target = +counter.getAttribute('data-target');
                const count = +counter.innerText;
                const inc = target / speed;

                if (count < target) {{
                    counter.innerText = Math.ceil(count + inc);
                    setTimeout(animateCounters, 10);
                }} else {{
                    counter.innerText = target + '+';
                }}
            }});
        }};

        // Trigger counter on scroll
        const aboutSection = document.getElementById('about');
        let started = false;
        window.addEventListener('scroll', () => {{
            if(aboutSection && window.scrollY > (aboutSection.offsetTop - 400) && !started) {{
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
        "primary_color": "#f4d0cf", # Soft pink
        "secondary_color": "#333333", # Charcoal
        "bg_color": "#ffffff",
        "text_color": "#4a4a4a",
        "card_bg": "#fafafa",
        "footer_bg": "#fafafa",
        "hero_headline": "Timeless Beauty, Styled to Perfection",
        "hero_image": "https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#333333",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#6c757d",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo2.html",
        "title": "Luxury Spa",
        "primary_color": "#d4af37", # Gold
        "secondary_color": "#f8f9fa", # Off-white for headings
        "bg_color": "#121212", # Dark
        "text_color": "#cfcfcf",
        "card_bg": "#1e1e1e",
        "footer_bg": "#1a1a1a",
        "hero_headline": "Indulge in Luxury Beauty Care",
        "hero_image": "https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(18, 18, 18, 0.8)",
        "nav_bg_scroll": "rgba(18, 18, 18, 0.98)",
        "btn_text": "#121212",
        "btn_outline_hover_text": "#121212",
        "hero_img_style": "right: 0; width: 50%; opacity: 0.7;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "linear-gradient(to right, #121212 40%, transparent)",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#aaaaaa",
        "cta_text": "#121212"
    },
    {
        "filename": "demo3.html",
        "title": "Friendly Local Salon",
        "primary_color": "#ffb6b9", # Warm pastel
        "secondary_color": "#2c3e50", # Navy
        "bg_color": "#fdf7f2", # Warm off-white
        "text_color": "#5d4037",
        "card_bg": "#ffffff",
        "footer_bg": "#f9ece4",
        "hero_headline": "Your Neighborhood Beauty Studio",
        "hero_image": "https://images.pexels.com/photos/3993212/pexels-photo-3993212.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(253, 247, 242, 0.8)",
        "nav_bg_scroll": "rgba(253, 247, 242, 0.95)",
        "btn_text": "#2c3e50",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; border-radius: 40px 0 0 40px; margin: 20px 0;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#795548",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo4.html",
        "title": "Modern Beauty Studio",
        "primary_color": "#e83e8c", # Elegant pink/magenta
        "secondary_color": "#212529",
        "bg_color": "#ffffff",
        "text_color": "#495057",
        "card_bg": "#f8f9fa",
        "footer_bg": "#f8f9fa",
        "hero_headline": "Modern Beauty for the Modern You",
        "hero_image": "https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; clip-path: polygon(20% 0, 100% 0, 100% 100%, 0 100%);",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#6c757d",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo5.html",
        "title": "Rustic Organic Spa",
        "primary_color": "#8f9779", # Earthy green
        "secondary_color": "#4a4036", # Earthy brown
        "bg_color": "#f4f1ea",
        "text_color": "#5c544d",
        "card_bg": "#ffffff",
        "footer_bg": "#e9e5db",
        "hero_headline": "Natural Beauty, Naturally You",
        "hero_image": "https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(244, 241, 234, 0.8)",
        "nav_bg_scroll": "rgba(244, 241, 234, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; border-radius: 50% 0 0 50%; height: 90%; top: 5%;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#8b7e74",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo6.html",
        "title": "Chic Hair Salon",
        "primary_color": "#d5b48e", # Soft beige
        "secondary_color": "#111111", # Almost black
        "bg_color": "#faf9f6",
        "text_color": "#333333",
        "card_bg": "#ffffff",
        "footer_bg": "#f0ebe1",
        "hero_headline": "Where Style Meets Confidence",
        "hero_image": "https://images.pexels.com/photos/3992870/pexels-photo-3992870.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(250, 249, 246, 0.8)",
        "nav_bg_scroll": "rgba(250, 249, 246, 0.95)",
        "btn_text": "#111111",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "left: 0; width: 100%; height: 100%;",
        "hero_text_col": "col-lg-8 mx-auto text-center",
        "hero_overlay": "rgba(250, 249, 246, 0.85)",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#666666",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo7.html",
        "title": "Bold Barber Shop",
        "primary_color": "#dc3545", # Red
        "secondary_color": "#ffffff",
        "bg_color": "#111111", # Very Dark
        "text_color": "#dddddd",
        "card_bg": "#1a1a1a",
        "footer_bg": "#0a0a0a",
        "hero_headline": "Sharp Cuts. Sharp Style.",
        "hero_image": "https://images.pexels.com/photos/2040189/pexels-photo-2040189.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(17, 17, 17, 0.8)",
        "nav_bg_scroll": "rgba(17, 17, 17, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#111111",
        "hero_img_style": "right: 0; width: 50%; filter: grayscale(100%);",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "linear-gradient(to right, #111111 50%, transparent)",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#999999",
        "cta_text": "#111111"
    },
    {
        "filename": "demo8.html",
        "title": "Organic Wellness Spa",
        "primary_color": "#a8d5ba", # Light green
        "secondary_color": "#2c5f2d", # Dark green
        "bg_color": "#fcfdfc",
        "text_color": "#4a5d4e",
        "card_bg": "#f4f8f5",
        "footer_bg": "#e9f2eb",
        "hero_headline": "Relax. Refresh. Rejuvenate.",
        "hero_image": "https://images.pexels.com/photos/3764013/pexels-photo-3764013.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(252, 253, 252, 0.8)",
        "nav_bg_scroll": "rgba(252, 253, 252, 0.95)",
        "btn_text": "#2c5f2d",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; opacity: 0.8;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#6b806f",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo9.html",
        "title": "Trendy Nail Bar",
        "primary_color": "#00f2fe", # Bright cyan/neon
        "secondary_color": "#1f1c2c", # Dark purple
        "bg_color": "#f4f4f8",
        "text_color": "#333333",
        "card_bg": "#ffffff",
        "footer_bg": "#ebebef",
        "hero_headline": "Express Yourself Through Nail Art",
        "hero_image": "https://images.pexels.com/photos/887352/pexels-photo-887352.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(244, 244, 248, 0.8)",
        "nav_bg_scroll": "rgba(244, 244, 248, 0.95)",
        "btn_text": "#1f1c2c",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; clip-path: circle(70% at 80% 50%);",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#777777",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo10.html",
        "title": "Family Beauty Salon",
        "primary_color": "#ffca28", # Warm amber
        "secondary_color": "#3e2723", # Dark brown
        "bg_color": "#fffdf7",
        "text_color": "#5d4037",
        "card_bg": "#ffffff",
        "footer_bg": "#fdf7e3",
        "hero_headline": "Beauty Services for the Whole Family",
        "hero_image": "https://images.pexels.com/photos/3993306/pexels-photo-3993306.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(255, 253, 247, 0.8)",
        "nav_bg_scroll": "rgba(255, 253, 247, 0.95)",
        "btn_text": "#3e2723",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#8d6e63",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo11.html",
        "title": "Bridal Makeup Studio",
        "primary_color": "#9c27b0", # Elegant purple
        "secondary_color": "#343a40",
        "bg_color": "#fcf8fd",
        "text_color": "#495057",
        "card_bg": "#ffffff",
        "footer_bg": "#f5eaf8",
        "hero_headline": "Your Perfect Bridal Glow",
        "hero_image": "https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(252, 248, 253, 0.8)",
        "nav_bg_scroll": "rgba(252, 248, 253, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "left: 0; width: 100%; height: 100%;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "linear-gradient(to right, #fcf8fd 60%, transparent)",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#868e96",
        "cta_text": "#ffffff"
    },
    {
        "filename": "demo12.html",
        "title": "Creative Beauty Lab",
        "primary_color": "#ff007f", # Hot pink gradient vibe
        "secondary_color": "#000000",
        "bg_color": "#ffffff",
        "text_color": "#333333",
        "card_bg": "#f8f9fa",
        "footer_bg": "#f1f3f5",
        "hero_headline": "Where Beauty Meets Creativity",
        "hero_image": "https://images.pexels.com/photos/1721558/pexels-photo-1721558.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2",
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_img_style": "right: 0; width: 50%; display: flex; align-items: center; justify-content: center;",
        "hero_text_col": "col-lg-6",
        "hero_overlay": "transparent",
        "text_shadow": "none",
        "text_shadow_p": "none",
        "text_muted": "#6c757d",
        "cta_text": "#ffffff"
    }
]

for i, m in enumerate(mockups):
    m["idx"] = i + 1
    content = template.format(**m)
    with open(m["filename"], "w") as f:
        f.write(content)
    print(f"Generated {m['filename']}")
