import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Salon Name] | {title} - Gallery</title>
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

        /* Heroes */
        .page-header {{ padding: 150px 0 80px; text-align: center; position: relative; background: {card_bg}; overflow: hidden; }}
        .page-header::before {{ content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: url('https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=1600') center/cover; opacity: 0.1; filter: grayscale(50%); animation: slowZoom 30s infinite alternate; }}
        .page-header-content {{ position: relative; z-index: 1; }}
        .breadcrumb {{ justify-content: center; background: transparent; padding: 0; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }}
        .breadcrumb a {{ color: var(--primary); text-decoration: none; }}
        .breadcrumb-item.active {{ color: var(--secondary); }}
        @keyframes slowZoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.1); }} }}

        /* Filter System */
        .filter-container {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-bottom: 50px; }}
        .filter-btn {{ background: transparent; border: 1px solid var(--secondary); padding: 8px 24px; border-radius: 30px; color: var(--secondary); font-weight: 500; transition: all 0.3s; margin: 0 5px; }}
        .filter-btn.active, .filter-btn:hover {{ background: var(--primary); border-color: var(--primary); color: {btn_text}; box-shadow: 0 4px 15px rgba(0,0,0,0.1); transform: translateY(-2px); }}

        /* Gallery Grid (Masonry effect using CSS Columns) */
        .gallery-wrap {{ column-count: 3; column-gap: 20px; padding-bottom: 50px; }}
        @media (max-width: 991px) {{ .gallery-wrap {{ column-count: 2; }} }}
        @media (max-width: 767px) {{ .gallery-wrap {{ column-count: 1; }} }}
        
        .gallery-item {{ break-inside: avoid; margin-bottom: 20px; position: relative; border-radius: 12px; overflow: hidden; display: block; background: {card_bg}; box-shadow: 0 5px 15px rgba(0,0,0,0.05); cursor: pointer; }}
        .gallery-item img {{ width: 100%; display: block; transition: transform 0.6s ease; }}
        
        .gallery-overlay {{ position: absolute; inset: 0; background: linear-gradient(to top, rgba(0,0,0,0.8), rgba(0,0,0,0.2) 50%, transparent); opacity: 0; transition: opacity 0.4s ease; display: flex; flex-direction: column; justify-content: flex-end; padding: 25px; }}
        .gallery-item:hover .gallery-overlay {{ opacity: 1; }}
        .gallery-item:hover img {{ transform: scale(1.1); }}
        
        .gallery-overlay h4 {{ color: #fff; margin-bottom: 5px; font-size: 1.25rem; transform: translateY(20px); transition: transform 0.4s ease; }}
        .gallery-overlay p {{ color: var(--primary); font-size: 0.9rem; font-weight: 600; text-transform: uppercase; margin: 0; transform: translateY(20px); transition: transform 0.4s ease 0.1s; letter-spacing: 1px; }}
        .gallery-item:hover .gallery-overlay h4, .gallery-item:hover .gallery-overlay p {{ transform: translateY(0); }}

        .gallery-zoom-icon {{ position: absolute; top: 20px; right: 20px; width: 40px; height: 40px; background: rgba(255,255,255,0.2); backdrop-filter: blur(5px); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #fff; opacity: 0; transition: opacity 0.3s, background 0.3s; }}
        .gallery-item:hover .gallery-zoom-icon {{ opacity: 1; }}
        .gallery-zoom-icon:hover {{ background: var(--primary); color: {btn_text}; }}

        /* Before & After Section */
        .ba-slider {{ position: relative; overflow: hidden; border-radius: 12px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); margin-bottom: 30px; cursor: ew-resize; }}
        .ba-slider img {{ width: 100%; display: block; user-select: none; pointer-events: none; }}
        .ba-after {{ position: absolute; top: 0; left: 0; width: 50%; height: 100%; overflow: hidden; border-right: 2px solid white; }}
        .ba-handle {{ position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 40px; height: 40px; background: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 0 10px rgba(0,0,0,0.3); color: var(--primary); font-size: 1.2rem; pointer-events: none; z-index: 10; }}
        .ba-label {{ position: absolute; bottom: 20px; padding: 5px 15px; background: rgba(0,0,0,0.6); color: white; border-radius: 20px; font-size: 0.8rem; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; }}
        .ba-label-before {{ right: 20px; }}
        .ba-label-after {{ left: 20px; z-index: 5; }}
        
        /* Video Section */
        .video-card {{ position: relative; border-radius: 12px; overflow: hidden; box-shadow: 0 5px 15px rgba(0,0,0,0.1); cursor: pointer; }}
        .video-card img {{ width: 100%; height: 250px; object-fit: cover; transition: transform 0.5s; }}
        .video-card:hover img {{ transform: scale(1.05); filter: brightness(0.8); }}
        .play-btn {{ position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); width: 60px; height: 60px; background: rgba(255,255,255,0.9); border-radius: 50%; display: flex; align-items: center; justify-content: center; color: var(--primary); font-size: 1.5rem; box-shadow: 0 0 20px rgba(0,0,0,0.2); transition: all 0.3s; z-index: 2; padding-left: 5px; }}
        .video-card:hover .play-btn {{ background: var(--primary); color: {btn_text}; transform: translate(-50%, -50%) scale(1.1); box-shadow: 0 0 0 10px rgba(255,255,255,0.2); }}

        /* Instagram Section */
        .insta-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; }}
        @media (max-width: 768px) {{ .insta-grid {{ grid-template-columns: repeat(2, 1fr); }} }}
        .insta-item {{ position: relative; border-radius: 8px; overflow: hidden; aspect-ratio: 1; }}
        .insta-item img {{ width: 100%; height: 100%; object-fit: cover; transition: 0.5s; }}
        .insta-overlay {{ position: absolute; inset: 0; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; color: white; opacity: 0; transition: 0.3s; }}
        .insta-item:hover .insta-overlay {{ opacity: 1; }}
        .insta-item:hover img {{ transform: scale(1.1); }}
        .insta-overlay i {{ font-size: 2rem; margin: 0 10px; cursor: pointer; transition: 0.2s; }}
        .insta-overlay i:hover {{ color: var(--primary); transform: scale(1.2); }}

        /* Lightbox Modal */
        #lightboxModal .modal-content {{ background: transparent; border: none; box-shadow: none; }}
        #lightboxModal .modal-header {{ border: none; padding-bottom: 0; position: absolute; top: 0; right: 0; z-index: 10; }}
        #lightboxModal .btn-close {{ background-color: white; opacity: 0.8; padding: 10px; margin: 10px; border-radius: 50%; }}
        #lightboxImg {{ width: 100%; max-height: 80vh; object-fit: contain; border-radius: 8px; box-shadow: 0 10px 40px rgba(0,0,0,0.5); }}
        #lightboxCaption {{ color: white; text-align: center; margin-top: 15px; font-weight: 500; font-size: 1.1rem; }}
        #lightboxCategory {{ color: var(--primary); font-weight: 600; text-transform: uppercase; font-size: 0.85rem; letter-spacing: 1px; }}

        /* CTA Section */
        .cta-booking {{ padding: 100px 0; background: linear-gradient(135deg, {card_bg} 0%, var(--bg-color) 100%); position: relative; border-top: 1px solid rgba(0,0,0,0.05); border-bottom: 1px solid rgba(0,0,0,0.05); text-align: center; }}
        
        /* Testimonials */
        .testimonial-card {{ background: {card_bg}; padding: 30px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); transition: transform 0.3s; border: 1px solid rgba(255,255,255,0.05); }}
        .testimonial-card:hover {{ transform: translateY(-5px); box-shadow: 0 15px 30px rgba(0,0,0,0.08); }}
        .client-img {{ width: 70px; height: 70px; border-radius: 50%; object-fit: cover; border: 3px solid var(--primary); }}
        .text-muted {{ color: {text_muted} !important; }}

        /* Floating Buttons */
        .whatsapp-float {{ position: fixed; bottom: 30px; right: 30px; background-color: #25d366; color: #FFF !important; border-radius: 50%; width: 60px; height: 60px; display: flex; align-items: center; justify-content: center; font-size: 30px; box-shadow: 2px 2px 10px rgba(0,0,0,0.2); z-index: 1000; animation: pulse-green 2s infinite; transition: transform 0.3s; text-decoration: none; }}
        .whatsapp-float:hover {{ transform: scale(1.1); color: white; }}
        @keyframes pulse-green {{ 0% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0.7); }} 70% {{ box-shadow: 0 0 0 15px rgba(37, 211, 102, 0); }} 100% {{ box-shadow: 0 0 0 0 rgba(37, 211, 102, 0); }} }}

        /* Mobile Sticky Bar */
        .mobile-sticky-bar {{ position: fixed; bottom: 0; left: 0; width: 100%; background: {card_bg}; box-shadow: 0 -2px 10px rgba(0,0,0,0.1); display: flex; z-index: 999; padding: 10px; border-top: 1px solid rgba(255,255,255,0.05); }}
        .mobile-sticky-bar .btn {{ flex: 1; margin: 0 5px; }}
        @media (min-width: 768px) {{ .mobile-sticky-bar {{ display: none; }} }}
        
        /* Layout Utils */
        section {{ padding: 100px 0; }}
        .section-header {{ text-align: center; margin-bottom: 60px; position: relative; }}
        .divider {{ height: 2px; width: 80px; background-color: var(--primary); margin: 20px auto; }}
        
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
            <a class="navbar-brand" href="index.html">Salon Name.</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navLinks" style="border-color: var(--secondary); color: var(--secondary);">
                <i class="fa-solid fa-bars"></i>
            </button>
            <div class="collapse navbar-collapse" id="navLinks">
                <ul class="navbar-nav mx-auto">
                    <li class="nav-item"><a class="nav-link" href="{landing_page}">Home</a></li>
                    <li class="nav-item"><a class="nav-link" href="{services_page}">Services</a></li>
                    <li class="nav-item"><a class="nav-link" href="{about_page}">About</a></li>
                    <li class="nav-item"><a class="nav-link active" href="{gallery_page}">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link" href="{testimonials_page}">Testimonials</a></li>
                </ul>
                <a href="#book" class="btn btn-custom">Book Appointment</a>
            </div>
        </div>
    </nav>

    <!-- Page Header -->
    <header class="page-header">
        <div class="container page-header-content">
            <h1 data-aos="fade-up" data-aos-duration="1000">Where Style Meets Perfection</h1>
            <nav aria-label="breadcrumb" data-aos="fade-up" data-aos-delay="200">
                <ol class="breadcrumb">
                    <li class="breadcrumb-item"><a href="{landing_page}">Home</a></li>
                    <li class="breadcrumb-item active" aria-current="page">Gallery</li>
                </ol>
            </nav>
            <p class="mt-3 mx-auto text-muted" style="max-width: 600px;" data-aos="fade-up" data-aos-delay="300">Explore our beauty transformations, elegant salon interior, and the artistry of our professional stylists.</p>
        </div>
    </header>

    <!-- Main Gallery Section -->
    <section class="gallery-main py-5" id="gallery">
        <div class="container">
            
            <!-- Filters -->
            <div class="filter-container" data-aos="fade-up">
                <button class="filter-btn active" data-filter="all">All</button>
                <button class="filter-btn" data-filter="hair">Hair Styling</button>
                <button class="filter-btn" data-filter="makeup">Makeup</button>
                <button class="filter-btn" data-filter="nails">Nail Art</button>
                <button class="filter-btn" data-filter="spa">Spa</button>
                <button class="filter-btn" data-filter="interior">Interior</button>
            </div>

            <!-- Masonry Grid -->
            <div class="gallery-wrap mt-4" id="galleryGrid">
                
                <!-- Hair 1 -->
                <div class="gallery-item" data-category="hair" data-aos="fade-up">
                    <img src="https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hair Styling">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Hair Styling</p>
                        <h4>Voluminous Blowout</h4>
                    </div>
                </div>

                <!-- Interior 1 -->
                <div class="gallery-item" data-category="interior" data-aos="fade-up" data-aos-delay="100">
                    <img src="https://images.pexels.com/photos/973401/pexels-photo-973401.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Salon Interior">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Interior</p>
                        <h4>Luxurious Reception Area</h4>
                    </div>
                </div>

                <!-- Makeup 1 -->
                <div class="gallery-item" data-category="makeup" data-aos="fade-up" data-aos-delay="200">
                    <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Bridal Makeup">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Makeup</p>
                        <h4>Bridal Glow</h4>
                    </div>
                </div>

                <!-- Spa 1 -->
                <div class="gallery-item" data-category="spa" data-aos="fade-up">
                    <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Facial Treatment">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Spa & Skin</p>
                        <h4>Hydrating Facial</h4>
                    </div>
                </div>

                <!-- Nails 1 -->
                <div class="gallery-item" data-category="nails" data-aos="fade-up" data-aos-delay="100">
                    <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Nail Art">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Nail Art</p>
                        <h4>Premium Gel Manicure</h4>
                    </div>
                </div>

                <!-- Hair 2 -->
                <div class="gallery-item" data-category="hair" data-aos="fade-up" data-aos-delay="200">
                    <img src="https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hair Coloring">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Hair Styling</p>
                        <h4>Balayage Transformation</h4>
                    </div>
                </div>

                <!-- Spa 2 -->
                <div class="gallery-item" data-category="spa" data-aos="fade-up">
                    <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Massage">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Spa & Skin</p>
                        <h4>Aromatherapy Massage</h4>
                    </div>
                </div>

                <!-- Hair 3 -->
                <div class="gallery-item" data-category="hair" data-aos="fade-up" data-aos-delay="100">
                    <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Haircut">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Hair Styling</p>
                        <h4>Precision Cut</h4>
                    </div>
                </div>

                <!-- Nail 2 -->
                <div class="gallery-item" data-category="nails" data-aos="fade-up" data-aos-delay="200">
                    <img src="https://images.pexels.com/photos/887352/pexels-photo-887352.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Nail Bar">
                    <div class="gallery-overlay" onclick="openLightbox(this)">
                        <span class="gallery-zoom-icon"><i class="fa-solid fa-expand"></i></span>
                        <p>Nail Art</p>
                        <h4>Creative Nail Design</h4>
                    </div>
                </div>

            </div>
        </div>
    </section>

    <!-- Before & After Section -->
    <section class="bg-white" id="transformations">
        <div class="container pb-5">
            <div class="section-header" data-aos="fade-up">
                <h2>Transformations</h2>
                <div class="divider"></div>
                <p class="text-muted">Slide to see the incredible results our stylists achieve.</p>
            </div>
            
            <div class="row mt-5">
                <div class="col-lg-6 mb-4" data-aos="fade-right">
                    <h5 class="mb-3 text-center" style="font-family: var(--font-heading); color: var(--secondary);">Color Correction</h5>
                    <div class="ba-slider" id="slider1">
                        <!-- Background Image (Before) -->
                        <img src="https://images.pexels.com/photos/3993444/pexels-photo-3993444.jpeg?auto=compress&cs=tinysrgb&w=800" class="ba-img-before" alt="Before">
                        <div class="ba-label ba-label-before">Before</div>
                        
                        <!-- Foreground Image (After) -->
                        <div class="ba-after">
                            <img src="https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=800" class="ba-img-after" alt="After">
                            <div class="ba-label ba-label-after">After</div>
                        </div>
                        
                        <!-- Slider Handle -->
                        <div class="ba-handle"><i class="fa-solid fa-arrows-left-right"></i></div>
                    </div>
                </div>
                
                <div class="col-lg-6 mb-4" data-aos="fade-left">
                    <h5 class="mb-3 text-center" style="font-family: var(--font-heading); color: var(--secondary);">Facial Rejuvenation</h5>
                    <div class="ba-slider" id="slider2">
                        <img src="https://images.pexels.com/photos/3782787/pexels-photo-3782787.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Before">
                        <div class="ba-label ba-label-before">Before</div>
                        
                        <div class="ba-after">
                            <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="After">
                            <div class="ba-label ba-label-after">After</div>
                        </div>
                        
                        <div class="ba-handle"><i class="fa-solid fa-arrows-left-right"></i></div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Video Showcase Section -->
    <section style="background-color: {card_bg};">
        <div class="container">
            <div class="section-header" data-aos="fade-up">
                <h2>Behind The Scenes</h2>
                <div class="divider"></div>
            </div>
            
            <div class="row mt-4">
                <div class="col-md-4 mb-4" data-aos="zoom-in" data-aos-delay="0">
                    <div class="video-card">
                        <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Video thumbnail">
                        <div class="play-btn"><i class="fa-solid fa-play"></i></div>
                    </div>
                    <h5 class="mt-3 text-center" style="font-family: var(--font-heading);">Masterclass Haircut</h5>
                </div>
                <div class="col-md-4 mb-4" data-aos="zoom-in" data-aos-delay="100">
                    <div class="video-card">
                        <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Video thumbnail">
                        <div class="play-btn"><i class="fa-solid fa-play"></i></div>
                    </div>
                    <h5 class="mt-3 text-center" style="font-family: var(--font-heading);">Bridal Makeup Session</h5>
                </div>
                <div class="col-md-4 mb-4" data-aos="zoom-in" data-aos-delay="200">
                    <div class="video-card">
                        <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Video thumbnail">
                        <div class="play-btn"><i class="fa-solid fa-play"></i></div>
                    </div>
                    <h5 class="mt-3 text-center" style="font-family: var(--font-heading);">Spa Environment Tour</h5>
                </div>
            </div>
        </div>
    </section>

    <!-- Instagram Feed Style -->
    <section class="bg-white pb-0">
        <div class="container-fluid px-0">
            <div class="section-header mb-4" data-aos="fade-up">
                <h2>Follow Our Journey</h2>
                <p class="text-muted"><i class="fa-brands fa-instagram me-2" style="color: var(--primary);"></i>@salon_name_official</p>
            </div>
            
            <div class="insta-grid">
                <div class="insta-item">
                    <img src="https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Instagram">
                    <div class="insta-overlay">
                        <i class="fa-solid fa-heart"></i>
                        <i class="fa-solid fa-comment"></i>
                    </div>
                </div>
                <div class="insta-item">
                    <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Instagram">
                    <div class="insta-overlay">
                        <i class="fa-solid fa-heart"></i>
                        <i class="fa-solid fa-comment"></i>
                    </div>
                </div>
                <div class="insta-item">
                    <img src="https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Instagram">
                    <div class="insta-overlay">
                        <i class="fa-solid fa-heart"></i>
                        <i class="fa-solid fa-comment"></i>
                    </div>
                </div>
                <div class="insta-item">
                    <img src="https://images.pexels.com/photos/1721558/pexels-photo-1721558.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Instagram">
                    <div class="insta-overlay">
                        <i class="fa-solid fa-heart"></i>
                        <i class="fa-solid fa-comment"></i>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Call to Action Booking Area -->
    <section class="cta-booking" id="book">
        <div class="container" data-aos="zoom-in">
            <h2 class="mb-3">Love What You See?</h2>
            <p class="mb-5 text-muted mx-auto" style="max-width: 600px;">Book your beauty session today and let our experts create your next stunning look.</p>
            <div class="d-flex justify-content-center flex-wrap gap-3">
                <a href="#" class="btn btn-custom btn-lg"><i class="fa-regular fa-calendar-check me-2"></i>Book Appointment</a>
                <a href="#" class="btn btn-outline-custom btn-lg"><i class="fa-solid fa-phone me-2"></i>Call Now</a>
                <a href="#" class="btn btn-lg" style="background: #25d366; color: white; border-radius: 30px; font-weight: 600;"><i class="fa-brands fa-whatsapp me-2"></i>WhatsApp Chat</a>
            </div>
        </div>
    </section>

    <!-- Lightbox Modal -->
    <div class="modal fade" id="lightboxModal" tabindex="-1" aria-hidden="true" style="background: rgba(0,0,0,0.9); backdrop-filter: blur(5px);">
        <div class="modal-dialog modal-dialog-centered modal-xl">
            <div class="modal-content">
                <div class="modal-header">
                    <button type="button" class="btn-close shadow-none" data-bs-dismiss="modal" aria-label="Close"></button>
                </div>
                <div class="modal-body text-center p-0 pt-4">
                    <img id="lightboxImg" src="" alt="Gallery Full View">
                    <div class="mt-3 pb-3">
                        <div id="lightboxCategory"></div>
                        <div id="lightboxCaption"></div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Footer -->
    <footer>
        <div class="container">
            <div class="row pt-4 pb-3">
                <div class="col-lg-4 mb-4">
                    <a class="navbar-brand mb-3 d-block" href="{landing_page}" style="font-family: var(--font-heading); font-size: 1.8rem; font-weight: 700; color: var(--secondary); text-decoration: none;">Salon Name.</a>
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
        AOS.init({{ once: true, offset: 50, duration: 800 }});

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

        // Filter Gallery Logic
        const filterBtns = document.querySelectorAll('.filter-btn');
        const galleryItems = document.querySelectorAll('.gallery-item');

        filterBtns.forEach(btn => {{
            btn.addEventListener('click', () => {{
                filterBtns.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                const filter = btn.getAttribute('data-filter');
                
                galleryItems.forEach(item => {{
                    if(filter === 'all' || item.getAttribute('data-category') === filter) {{
                        item.style.display = 'block';
                        setTimeout(() => item.style.opacity = '1', 50);
                    }} else {{
                        item.style.opacity = '0';
                        setTimeout(() => item.style.display = 'none', 300);
                    }}
                }});
                
                // Triggers relayout
                setTimeout(() => AOS.refresh(), 350);
            }});
        }});

        // Lightbox functionality
        function openLightbox(element) {{
            const img = element.previousElementSibling.src;
            const category = element.querySelector('p').innerText;
            const title = element.querySelector('h4').innerText;
            
            document.getElementById('lightboxImg').src = img;
            document.getElementById('lightboxCategory').innerText = category;
            document.getElementById('lightboxCaption').innerText = title;
            
            const modal = new bootstrap.Modal(document.getElementById('lightboxModal'));
            modal.show();
        }}

        // Before/After Slider Logic
        document.querySelectorAll('.ba-slider').forEach(slider => {{
            let isDown = false;
            let startX;
            let currentWidth;
            const afterView = slider.querySelector('.ba-after');
            const handle = slider.querySelector('.ba-handle');

            slider.addEventListener('mousedown', (e) => {{
                isDown = true;
            }});

            window.addEventListener('mouseup', () => {{
                isDown = false;
            }});

            slider.addEventListener('mousemove', (e) => {{
                if(!isDown) return;
                e.preventDefault();
                moveSlider(e.pageX, slider);
            }});

            // Touch support
            slider.addEventListener('touchstart', (e) => {{
                isDown = true;
            }});
            
            window.addEventListener('touchend', () => {{
                isDown = false;
            }});
            
            slider.addEventListener('touchmove', (e) => {{
                if(!isDown) return;
                moveSlider(e.touches[0].pageX, slider);
            }});

            function moveSlider(pageX, container) {{
                const rect = container.getBoundingClientRect();
                // Get mouse x position relative to the container
                let x = pageX - rect.left - window.scrollX;
                
                // Set boundaries
                if(x < 0) x = 0;
                if(x > rect.width) x = rect.width;
                
                // Calculate percentage
                let percentage = (x / rect.width) * 100;
                
                // Update elements
                afterView.style.width = percentage + '%';
                handle.style.left = percentage + '%';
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
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#333333",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(18, 18, 18, 0.8)",
        "nav_bg_scroll": "rgba(18, 18, 18, 0.98)",
        "btn_text": "#121212",
        "btn_outline_hover_text": "#121212",
        "hero_overlay": "linear-gradient(to right, #121212 40%, transparent)",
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
        "nav_bg": "rgba(253, 247, 242, 0.8)",
        "nav_bg_scroll": "rgba(253, 247, 242, 0.95)",
        "btn_text": "#2c3e50",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(244, 241, 234, 0.8)",
        "nav_bg_scroll": "rgba(244, 241, 234, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(250, 249, 246, 0.8)",
        "nav_bg_scroll": "rgba(250, 249, 246, 0.95)",
        "btn_text": "#111111",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "rgba(250, 249, 246, 0.85)",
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
        "nav_bg": "rgba(17, 17, 17, 0.8)",
        "nav_bg_scroll": "rgba(17, 17, 17, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#111111",
        "hero_overlay": "linear-gradient(to right, #111111 50%, transparent)",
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
        "nav_bg": "rgba(252, 253, 252, 0.8)",
        "nav_bg_scroll": "rgba(252, 253, 252, 0.95)",
        "btn_text": "#2c5f2d",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(244, 244, 248, 0.8)",
        "nav_bg_scroll": "rgba(244, 244, 248, 0.95)",
        "btn_text": "#1f1c2c",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(255, 253, 247, 0.8)",
        "nav_bg_scroll": "rgba(255, 253, 247, 0.95)",
        "btn_text": "#3e2723",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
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
        "nav_bg": "rgba(252, 248, 253, 0.8)",
        "nav_bg_scroll": "rgba(252, 248, 253, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "linear-gradient(to right, #fcf8fd 60%, transparent)",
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
        "nav_bg": "rgba(255, 255, 255, 0.8)",
        "nav_bg_scroll": "rgba(255, 255, 255, 0.95)",
        "btn_text": "#ffffff",
        "btn_outline_hover_text": "#ffffff",
        "hero_overlay": "transparent",
        "text_muted": "#6c757d",
        "cta_text": "#ffffff"
    }
]

for i, m in enumerate(mockups):
    m["landing_page"] = m["filename"]
    m["services_page"] = f"services{i+1}.html"
    m["gallery_page"] = f"gallery{i+1}.html"
    m["about_page"] = f"about{i+1}.html"
    m["testimonials_page"] = f"testimonials{i+1}.html"
    
    content = template.format(**m)
    with open(m["gallery_page"], "w") as f:
        f.write(content)
    print(f"Generated {m['gallery_page']}")

