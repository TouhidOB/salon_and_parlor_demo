import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Salon Name] | {title} - Testimonials</title>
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

        /* Navbar */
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
        .testimonials-hero {{ padding: 180px 0 100px; background: {card_bg}; position: relative; overflow: hidden; text-align: center; }}
        .testimonials-hero img {{ position: absolute; top: 0; left: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.1; z-index: 0; animation: slowZoom 20s infinite alternate; }}
        .hero-content {{ position: relative; z-index: 1; }}
        @keyframes slowZoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.1); }} }}
        
        .breadcrumb {{ justify-content: center; background: transparent; padding: 0; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; margin-bottom: 20px; }}
        .breadcrumb a {{ color: var(--primary); text-decoration: none; }}
        .breadcrumb-item.active {{ color: var(--secondary); }}

        /* Ratings Summary */
        .rating-summary {{ padding: 80px 0; background: var(--bg-color); border-bottom: 1px solid rgba(0,0,0,0.05); }}
        .rating-number {{ font-size: 5rem; font-weight: 800; color: var(--secondary); line-height: 1; }}
        .stars-container i {{ color: #ffc107; font-size: 1.5rem; }}
        
        /* Filter Buttons */
        .filter-container {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-bottom: 50px; }}
        .filter-btn {{ background: transparent; border: 1px solid var(--secondary); padding: 8px 24px; border-radius: 30px; color: var(--secondary); font-weight: 500; transition: all 0.3s; }}
        .filter-btn.active, .filter-btn:hover {{ background: var(--primary); border-color: var(--primary); color: {btn_text}; transform: translateY(-2px); }}

        /* Testimonial Cards */
        .testimonial-card {{ background: var(--card_bg); padding: 40px; border-radius: 20px; border: 1px solid rgba(0,0,0,0.05); transition: all 0.4s; height: 100%; position: relative; }}
        .testimonial-card:hover {{ transform: translateY(-10px); box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
        .client-info {{ display: flex; align-items: center; margin-bottom: 20px; }}
        .client-img {{ width: 70px; height: 70px; border-radius: 50%; object-fit: cover; border: 3px solid var(--primary); margin-right: 15px; }}
        .client-meta h5 {{ margin: 0; font-size: 1.1rem; }}
        .client-meta span {{ font-size: 0.85rem; color: var(--primary); font-weight: 700; text-transform: uppercase; }}
        .quote-icon {{ position: absolute; top: 30px; right: 30px; font-size: 2rem; opacity: 0.1; color: var(--primary); }}
        .star-rating i {{ color: #ffc107; font-size: 0.9rem; }}
        .review-text {{ font-style: italic; line-height: 1.6; margin-top: 15px; }}

        /* Before & After */
        .ba-container {{ position: relative; border-radius: 15px; overflow: hidden; aspect-ratio: 16/9; margin-bottom: 30px; }}
        .ba-img {{ width: 100%; height: 100%; object-fit: cover; transition: 0.5s; }}
        .ba-overlay {{ position: absolute; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; opacity: 0; transition: 0.3s; }}
        .ba-container:hover .ba-overlay {{ opacity: 1; }}
        .ba-container:hover .ba-img {{ transform: scale(1.05); }}
        .ba-label {{ position: absolute; top: 15px; background: rgba(255,255,255,0.9); padding: 5px 15px; border-radius: 20px; font-weight: 700; font-size: 0.8rem; color: #333; }}
        .label-before {{ left: 15px; }}
        .label-after {{ right: 15px; }}

        /* Video Testimonials */
        .video-card {{ border-radius: 15px; overflow: hidden; position: relative; aspect-ratio: 16/9; cursor: pointer; }}
        .video-img {{ width: 100%; height: 100%; object-fit: cover; transition: 0.5s; }}
        .play-btn {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: rgba(0,0,0,0.3); color: white; font-size: 3.5rem; transition: 0.3s; }}
        .video-card:hover .play-btn {{ background: rgba(0,0,0,0.5); transform: scale(1.1); color: var(--primary); }}
        .video-card:hover .video-img {{ transform: scale(1.1); }}

        /* Social Proof Strip */
        .social-strip {{ background: var(--card_bg); padding: 40px 0; border-top: 1px solid rgba(0,0,0,0.05); border-bottom: 1px solid rgba(0,0,0,0.05); }}
        .social-badge {{ display: flex; align-items: center; gap: 10px; opacity: 0.7; transition: 0.3s; }}
        .social-badge:hover {{ opacity: 1; }}
        .social-badge i {{ font-size: 2rem; }}

        /* Stats Section */
        .stats-section {{ background: var(--secondary); color: {stats_text}; padding: 80px 0; text-align: center; }}
        .stat-item h3 {{ font-size: 3rem; color: var(--primary); margin-bottom: 5px; }}
        .stat-item p {{ font-weight: 600; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin: 0; opacity: 0.8; color: {stats_text}; }}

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
                    <li class="nav-item"><a class="nav-link" href="{about_page}">About</a></li>
                    <li class="nav-item"><a class="nav-link" href="{gallery_page}">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link active" href="{testimonials_page}">Testimonials</a></li>
                </ul>
                <a href="#book" class="btn btn-custom">Book Appointment</a>
            </div>
        </div>
    </nav>

    <!-- Hero Section -->
    <section class="testimonials-hero">
        <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=1600" alt="Happy Clients">
        <div class="container hero-content">
            <nav aria-label="breadcrumb" data-aos="fade-up">
                <ol class="breadcrumb">
                    <li class="breadcrumb-item"><a href="{landing_page}">Home</a></li>
                    <li class="breadcrumb-item active" aria-current="page">Testimonials</li>
                </ol>
            </nav>
            <h1 data-aos="fade-up" data-aos-delay="100">Loved by Thousands of Happy Clients</h1>
            <p class="text-muted mt-3 mx-auto" style="max-width: 600px;" data-aos="fade-up" data-aos-delay="200">Discover real stories from our satisfied customers who have experienced our premium beauty and wellness transformations.</p>
        </div>
    </section>

    <!-- Ratings Summary -->
    <section class="rating-summary text-center">
        <div class="container">
            <div class="row align-items-center">
                <div class="col-md-4 mb-4 mb-md-0" data-aos="zoom-in">
                    <div class="rating-number">4.8</div>
                    <div class="stars-container my-2">
                        <i class="fa-solid fa-star"></i>
                        <i class="fa-solid fa-star"></i>
                        <i class="fa-solid fa-star"></i>
                        <i class="fa-solid fa-star"></i>
                        <i class="fa-solid fa-star-half-stroke"></i>
                    </div>
                    <p class="text-muted fw-bold">1,250+ Verified Reviews</p>
                </div>
                <div class="col-md-8 text-md-start ps-lg-5" data-aos="fade-left">
                    <h2>Trust is our Foundation</h2>
                    <p class="text-muted">We take pride in our 4.8/5 average rating across [City]. Every review represents a personal journey toward beauty and confidence that we were honored to be part of.</p>
                    <div class="d-flex flex-wrap gap-4 mt-4">
                        <div class="social-badge"><i class="fa-brands fa-google text-danger"></i> <span><strong>4.9</strong> on Google</span></div>
                        <div class="social-badge"><i class="fa-brands fa-facebook-f text-primary"></i> <span><strong>4.8</strong> on Facebook</span></div>
                        <div class="social-badge"><i class="fa-brands fa-whatsapp text-success"></i> <span><strong>98%</strong> via Support</span></div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Testimonials Section -->
    <section id="testimonials-grid">
        <div class="container">
            
            <!-- Filters -->
            <div class="filter-container" data-aos="fade-up">
                <button class="filter-btn active" data-filter="all">All Reviews</button>
                <button class="filter-btn" data-filter="hair">Hair</button>
                <button class="filter-btn" data-filter="makeup">Makeup</button>
                <button class="filter-btn" data-filter="spa">Spa</button>
                <button class="filter-btn" data-filter="nails">Nails</button>
            </div>

            <div class="row g-4">
                <!-- Featured Review 1 -->
                <div class="col-lg-6 testimonial-item" data-category="hair" data-aos="fade-up">
                    <div class="testimonial-card">
                        <i class="fa-solid fa-quote-right quote-icon"></i>
                        <div class="client-info">
                            <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Sarah Johnson" class="client-img">
                            <div class="client-meta">
                                <h5>Sarah Johnson</h5>
                                <span>Balayage Coloring</span>
                                <div class="star-rating">
                                    <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                                </div>
                            </div>
                        </div>
                        <p class="review-text">"Absolutely loved my experience! The stylists really listen to what you want. My balayage turned out even better than the inspiration photos I brought in. Highly recommend!"</p>
                    </div>
                </div>

                <!-- Featured Review 2 -->
                <div class="col-lg-6 testimonial-item" data-category="spa" data-aos="fade-up" data-aos-delay="100">
                    <div class="testimonial-card">
                        <i class="fa-solid fa-quote-right quote-icon"></i>
                        <div class="client-info">
                            <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Michael Chen" class="client-img">
                            <div class="client-meta">
                                <h5>Michael Chen</h5>
                                <span>Aromatherapy Massage</span>
                                <div class="star-rating">
                                    <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                                </div>
                            </div>
                        </div>
                        <p class="review-text">"The most relaxing afternoon I've had in years. The atmosphere is truly therapeutic and the professional therapists know exactly how to release tension. I'll be back every month."</p>
                    </div>
                </div>

                <!-- Grid Item 1 -->
                <div class="col-lg-4 col-md-6 testimonial-item" data-category="nails" data-aos="fade-up">
                    <div class="testimonial-card">
                        <div class="client-info">
                            <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Emily Davis" class="client-img">
                            <div class="client-meta">
                                <h5>Emily Davis</h5>
                                <span>Gel Manicure</span>
                                <div class="star-rating">
                                    <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                                </div>
                            </div>
                        </div>
                        <p class="review-text small">"Best gel nails in the city! So many colors to choose from and they lasted nearly 4 weeks without a single chip."</p>
                    </div>
                </div>

                <!-- Grid Item 2 -->
                <div class="col-lg-4 col-md-6 testimonial-item" data-category="makeup" data-aos="fade-up" data-aos-delay="100">
                    <div class="testimonial-card">
                        <div class="client-info">
                            <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Jessica Lee" class="client-img">
                            <div class="client-meta">
                                <h5>Jessica Lee</h5>
                                <span>Bridal Makeup</span>
                                <div class="star-rating">
                                    <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                                </div>
                            </div>
                        </div>
                        <p class="review-text small">"They made me feel like a princess on my wedding day. The makeup was flawless and stayed perfect even after hours of dancing."</p>
                    </div>
                </div>

                <!-- Grid Item 3 -->
                <div class="col-lg-4 col-md-6 testimonial-item" data-category="hair" data-aos="fade-up" data-aos-delay="200">
                    <div class="testimonial-card">
                        <div class="client-info">
                            <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Daniel Smith" class="client-img">
                            <div class="client-meta">
                                <h5>Daniel Smith</h5>
                                <span>Luxury Haircut</span>
                                <div class="star-rating">
                                    <i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i><i class="fa-solid fa-star"></i>
                                </div>
                            </div>
                        </div>
                        <p class="review-text small">"Professional service from start to finish. The scalp massage during the wash was incredible. Best haircut I've had in years."</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Visual Proof Section (Before/After) -->
    <section style="background-color: var(--card-bg);">
        <div class="container">
            <div class="text-center mb-5" data-aos="fade-up">
                <h2>Visual Proof</h2>
                <div style="width: 80px; height: 3px; background: var(--primary); margin: 20px auto;"></div>
                <p class="text-muted">Real transformations, real smiles.</p>
            </div>
            
            <div class="row g-4">
                <div class="col-md-6" data-aos="fade-right">
                    <div class="ba-container shadow">
                        <span class="ba-label label-before">BEFORE</span>
                        <span class="ba-label label-after">AFTER</span>
                        <img src="https://images.pexels.com/photos/3992870/pexels-photo-3992870.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Transformation" class="ba-img">
                        <div class="ba-overlay">
                            <div class="text-center text-white p-4">
                                <i class="fa-solid fa-heart mb-3 fs-1 text-danger"></i>
                                <h4>"The best hair transformation I've ever had!"</h4>
                                <p class="small">- Maria K.</p>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="col-md-6" data-aos="fade-left">
                    <div class="ba-container shadow">
                        <span class="ba-label label-before">BEFORE</span>
                        <span class="ba-label label-after">AFTER</span>
                        <img src="https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Skin Care Transformation" class="ba-img">
                        <div class="ba-overlay">
                            <div class="text-center text-white p-4">
                                <i class="fa-solid fa-star mb-3 fs-1 text-warning"></i>
                                <h4>"My skin hasn't glowed like this in years."</h4>
                                <p class="small">- Sophie R.</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Video Testimonials Section -->
    <section>
        <div class="container">
            <div class="text-center mb-5" data-aos="fade-up">
                <h2>Video Stories</h2>
                <div style="width: 80px; height: 3px; background: var(--primary); margin: 20px auto;"></div>
            </div>
            
            <div class="row g-4 justify-content-center">
                <div class="col-md-5" data-aos="zoom-in">
                    <div class="video-card shadow" data-bs-toggle="modal" data-bs-target="#videoModal">
                        <img src="https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Client Story" class="video-img">
                        <div class="play-btn"><i class="fa-solid fa-play"></i></div>
                    </div>
                    <div class="mt-3 text-center">
                        <h5>A Day at the Salon</h5>
                        <p class="text-muted small">Featuring our regular client, Anna Bella</p>
                    </div>
                </div>
                <div class="col-md-5" data-aos="zoom-in" data-aos-delay="100">
                    <div class="video-card shadow" data-bs-toggle="modal" data-bs-target="#videoModal">
                        <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Spa Experience" class="video-img">
                        <div class="play-btn"><i class="fa-solid fa-play"></i></div>
                    </div>
                    <div class="mt-3 text-center">
                        <h5>Elite Relaxation Experience</h5>
                        <p class="text-muted small">Behind the scenes of our signature massage</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Video Modal -->
    <div class="modal fade" id="videoModal" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered modal-lg">
            <div class="modal-content bg-dark">
                <div class="modal-body p-0 position-relative">
                    <button type="button" class="btn-close btn-close-white position-absolute top-0 end-0 m-3 z-3" data-bs-dismiss="modal" aria-label="Close"></button>
                    <div class="ratio ratio-16x9">
                        <div class="d-flex align-items-center justify-content-center text-white bg-dark">
                            <div class="text-center">
                                <i class="fa-solid fa-film mb-3 fs-1"></i>
                                <p>Video Testimonial Placeholder</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Stats Section -->
    <section class="stats-section">
        <div class="container">
            <div class="row">
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in">
                    <h3 class="counter" data-target="3000">0</h3>
                    <p>Happy Clients</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="100">
                    <h3 class="counter" data-target="1200">0</h3>
                    <p>5-Star Reviews</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="200">
                    <h3 class="counter" data-target="98">0</h3>
                    <p>Satisfaction %</p>
                </div>
                <div class="col-md-3 col-6 mb-4" data-aos="zoom-in" data-aos-delay="300">
                    <h3 class="counter" data-target="10">0</h3>
                    <p>Years of Trust</p>
                </div>
            </div>
        </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section" id="book">
        <div class="container" data-aos="zoom-in">
            <h2>Join Thousands of Happy Clients</h2>
            <p class="text-muted mt-3 mb-5 mx-auto" style="max-width: 600px;">Experience the beauty transformation you've always dreamed of. Book your appointment with confidence today.</p>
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

        // Filter Testimonials
        const filterBtns = document.querySelectorAll('.filter-btn');
        const items = document.querySelectorAll('.testimonial-item');

        filterBtns.forEach(btn => {{
            btn.addEventListener('click', () => {{
                filterBtns.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                const filter = btn.getAttribute('data-filter');
                
                items.forEach(item => {{
                    if(filter === 'all' || item.getAttribute('data-category') === filter) {{
                        item.style.display = 'block';
                    }} else {{
                        item.style.display = 'none';
                    }}
                }});
                
                AOS.refresh();
            }});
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
                    counter.innerText = target + (target > 90 ? '%' : '+');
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
    with open(m["testimonials_page"], "w") as f:
        f.write(content)
    print(f"Generated {m['testimonials_page']}")
