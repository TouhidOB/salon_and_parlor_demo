import os

template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Salon Name] | {title} - Services</title>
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
        .page-header::before {{ content: ''; position: absolute; top: 0; left: 0; right: 0; bottom: 0; background: url('https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=1600') center/cover; opacity: 0.1; mix-blend-mode: multiply; filter: grayscale(50%); animation: slowZoom 30s infinite alternate; }}
        .page-header-content {{ position: relative; z-index: 1; }}
        .breadcrumb {{ justify-content: center; background: transparent; padding: 0; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }}
        .breadcrumb a {{ color: var(--primary); text-decoration: none; }}
        .breadcrumb-item.active {{ color: var(--secondary); }}
        @keyframes slowZoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.1); }} }}

        /* Filter System */
        .filter-container {{ display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin-bottom: 50px; }}
        .filter-btn {{ background: transparent; border: 1px solid var(--secondary); padding: 8px 24px; border-radius: 30px; color: var(--secondary); font-weight: 500; transition: all 0.3s; }}
        .filter-btn.active, .filter-btn:hover {{ background: var(--primary); border-color: var(--primary); color: {btn_text}; box-shadow: 0 4px 15px rgba(0,0,0,0.1); transform: translateY(-2px); }}

        /* Service Cards */
        .service-card {{ background: {card_bg}; border-radius: 12px; overflow: hidden; box-shadow: 0 5px 20px rgba(0,0,0,0.05); transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); margin-bottom: 30px; height: 100%; border: 1px solid rgba(255,255,255,0.05); position: relative; display: flex; flex-direction: column; }}
        .service-card:hover {{ transform: translateY(-10px) scale(1.02); box-shadow: 0 15px 35px rgba(0,0,0,0.1); }}
        .service-img-wrapper {{ overflow: hidden; height: 220px; position: relative; }}
        .service-img-wrapper::after {{ content: ''; position: absolute; top:0; left:0; width:100%; height:100%; background: linear-gradient(to top, rgba(0,0,0,0.6), transparent); transition: opacity 0.4s; opacity: 0; }}
        .service-card:hover .service-img-wrapper::after {{ opacity: 1; }}
        .service-card img {{ width: 100%; height: 100%; object-fit: cover; transition: transform 0.6s ease; }}
        .service-card:hover img {{ transform: scale(1.15); }}
        
        .service-duration {{ position: absolute; top: 15px; left: 15px; background: rgba(255,255,255,0.9); color: #111; padding: 5px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; z-index: 2; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        
        .service-card-body {{ padding: 25px; display: flex; flex-direction: column; flex-grow: 1; }}
        .service-header {{ display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 15px; }}
        .service-header h4 {{ font-size: 1.3rem; margin: 0; }}
        .service-price {{ color: var(--primary); font-weight: 700; font-size: 1.2rem; white-space: nowrap; margin-left: 10px; }}
        .service-desc {{ color: {text_muted}; font-size: 0.95rem; margin-bottom: 20px; flex-grow: 1; }}
        
        .service-actions {{ display: flex; gap: 10px; margin-top: auto; }}
        .btn-view {{ flex: 1; border: 1px solid var(--secondary); background: transparent; color: var(--secondary); border-radius: 30px; padding: 8px 0; font-weight: 600; transition: all 0.3s; text-align: center; }}
        .btn-view:hover {{ background: var(--secondary); color: {btn_outline_hover_text}; }}
        .btn-book-sm {{ flex: 1; background: var(--primary); color: {btn_text}; border-radius: 30px; padding: 8px 0; font-weight: 600; transition: all 0.3s; text-align: center; border: 1px solid var(--primary); }}
        .btn-book-sm:hover {{ background: transparent; color: var(--primary); }}

        /* Modal Styles */
        .modal-content {{ background: {card_bg}; color: var(--text-color); border: none; border-radius: 15px; overflow: hidden; }}
        .modal-header {{ border-bottom: 1px solid rgba(0,0,0,0.05); padding: 20px 30px; }}
        .modal-title {{ color: var(--secondary); font-family: var(--font-heading); }}
        .modal-body {{ padding: 0; }}
        .modal-img {{ width: 100%; height: 300px; object-fit: cover; }}
        .modal-details {{ padding: 30px; }}
        .modal-price-box {{ display: flex; justify-content: space-between; align-items: center; padding: 15px 0; border-bottom: 1px solid rgba(0,0,0,0.05); margin-bottom: 20px; }}
        .modal-price-box h3 {{ color: var(--primary); margin: 0; }}
        .benefit-list {{ list-style: none; padding: 0; }}
        .benefit-list li {{ margin-bottom: 10px; padding-left: 25px; position: relative; }}
        .benefit-list li::before {{ content: '\\f00c'; font-family: 'Font Awesome 6 Free'; font-weight: 900; color: var(--primary); position: absolute; left: 0; top: 2px; }}

        /* Counters Section */
        .stats-section {{ background-color: var(--secondary); color: {cta_text}; padding: 80px 0; }}
        .stat-item h3 {{ font-size: 3.5rem; color: var(--primary); margin-bottom: 10px; }}
        .stat-item p {{ font-weight: 500; letter-spacing: 1px; text-transform: uppercase; font-size: 0.9rem; opacity: 0.9; }}

        /* Process Section */
        .process-step {{ text-align: center; position: relative; padding: 20px; }}
        .process-icon {{ width: 80px; height: 80px; background: {card_bg}; border: 2px dashed var(--primary); border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 2rem; color: var(--primary); margin: 0 auto 20px; transition: all 0.3s; }}
        .process-step:hover .process-icon {{ background: var(--primary); color: {btn_text}; border-style: solid; transform: scale(1.1); }}
        @media (min-width: 992px) {{
            .process-arrow::after {{ content: '\\f061'; font-family: 'Font Awesome 6 Free'; font-weight: 900; position: absolute; right: -20px; top: 40px; color: var(--primary); font-size: 1.5rem; opacity: 0.5; }}
        }}

        /* CTA Section */
        .cta-booking {{ padding: 100px 0; background: linear-gradient(135deg, {card_bg} 0%, var(--bg-color) 100%); position: relative; border-top: 1px solid rgba(0,0,0,0.05); border-bottom: 1px solid rgba(0,0,0,0.05); text-align: center; }}
        
        /* Testimonials */
        .testimonial-card {{ background: {card_bg}; padding: 30px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.05); transition: transform 0.3s; border: 1px solid rgba(255,255,255,0.05); }}
        .testimonial-card:hover {{ transform: translateY(-5px); box-shadow: 0 15px 30px rgba(0,0,0,0.08); }}
        .client-img {{ width: 70px; height: 70px; border-radius: 50%; object-fit: cover; border: 3px solid var(--primary); }}
        .text-muted {{ color: {text_muted} !important; }}

        /* FAQ Accordion */
        .accordion-item {{ background-color: {card_bg}; border: 1px solid rgba(0,0,0,0.05); margin-bottom: 10px; border-radius: 8px !important; overflow: hidden; }}
        .accordion-button {{ background-color: transparent; color: var(--secondary); font-weight: 600; font-family: var(--font-heading); font-size: 1.1rem; padding: 20px; box-shadow: none !important; }}
        .accordion-button:not(.collapsed) {{ color: var(--primary); background-color: transparent; }}
        .accordion-button::after {{ filter: grayscale(1); opacity: 0.5; }}
        .accordion-body {{ color: {text_muted}; padding: 0 20px 20px; }}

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
        .section-header {{ text-align: center; margin-bottom: 60px; }}
        .divider {{ height: 2px; width: 80px; background-color: var(--primary); margin: 20px auto; }}
        .category-title {{ font-family: var(--font-heading); color: var(--secondary); margin-bottom: 30px; border-bottom: 1px solid rgba(0,0,0,0.05); padding-bottom: 15px; display: flex; align-items: center; gap: 10px; }}
        .category-title i {{ color: var(--primary); }}
        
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
                    <li class="nav-item"><a class="nav-link active" href="{services_page}">Services</a></li>
                    <li class="nav-item"><a class="nav-link" href="{about_page}">About</a></li>
                    <li class="nav-item"><a class="nav-link" href="{gallery_page}">Gallery</a></li>
                    <li class="nav-item"><a class="nav-link" href="{testimonials_page}">Testimonials</a></li>
                </ul>
                <a href="#book" class="btn btn-custom">Book Appointment</a>
            </div>
        </div>
    </nav>

    <!-- Page Header -->
    <header class="page-header">
        <div class="container page-header-content">
            <h1 data-aos="fade-up" data-aos-duration="1000">Our Premium Services</h1>
            <nav aria-label="breadcrumb" data-aos="fade-up" data-aos-delay="200">
                <ol class="breadcrumb">
                    <li class="breadcrumb-item"><a href="{landing_page}">Home</a></li>
                    <li class="breadcrumb-item active" aria-current="page">Services</li>
                </ol>
            </nav>
            <p class="mt-3 mx-auto text-muted" style="max-width: 600px;" data-aos="fade-up" data-aos-delay="300">Discover our extensive range of premium beauty treatments carefully curated to help you look and feel your absolute best.</p>
        </div>
    </header>

    <!-- Services Section -->
    <section class="services-main py-5">
        <div class="container">
            
            <!-- Filters -->
            <div class="filter-container" data-aos="fade-up">
                <button class="filter-btn active" data-filter="all">All Services</button>
                <button class="filter-btn" data-filter="hair">Hair</button>
                <button class="filter-btn" data-filter="skin">Skin & Facial</button>
                <button class="filter-btn" data-filter="nails">Nails</button>
                <button class="filter-btn" data-filter="makeup">Makeup</button>
                <button class="filter-btn" data-filter="spa">Spa</button>
            </div>

            <!-- Hair Services -->
            <div class="service-category mb-5" data-category="hair">
                <h3 class="category-title" data-aos="fade-right"><i class="fa-solid fa-scissors"></i> Hair Services</h3>
                <div class="row">
                    <!-- Service 1 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="100">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 45 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Precision Haircut">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Precision Haircut</h4>
                                    <span class="service-price">$60</span>
                                </div>
                                <p class="service-desc">Tailored haircut including a relaxing wash, scalp massage, and professional blow-dry styling.</p>
                                <div class="service-actions">
                                    <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Precision Haircut', '$60', '45 Min', 'https://images.pexels.com/photos/3992874/pexels-photo-3992874.jpeg?auto=compress&cs=tinysrgb&w=800', 'Tailored haircut including a relaxing wash, scalp massage, and professional blow-dry styling.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                    <!-- Service 2 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="200">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 120 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Balayage Coloring">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Balayage Coloring</h4>
                                    <span class="service-price">$180+</span>
                                </div>
                                <p class="service-desc">Hand-painted highlights for a natural, sun-kissed look that grows out beautifully without harsh lines.</p>
                                <div class="service-actions">
                                    <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Balayage Coloring', '$180+', '120 Min', 'https://images.pexels.com/photos/7143224/pexels-photo-7143224.jpeg?auto=compress&cs=tinysrgb&w=800', 'Hand-painted highlights for a natural, sun-kissed look that grows out beautifully without harsh lines. Includes gloss/toner.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                    <!-- Service 3 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="300">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 60 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Keratin Treatment">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Keratin Treatment</h4>
                                    <span class="service-price">$200</span>
                                </div>
                                <p class="service-desc">Smoothing treatment that eliminates frizz, improves hair health, and dramatically reduces styling time.</p>
                                <div class="service-actions">
                                    <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Keratin Treatment', '$200', '60 Min', 'https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=800', 'Smoothing treatment that eliminates frizz, improves hair health, and dramatically reduces styling time. Lasts 3-5 months.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Skin Services -->
            <div class="service-category mb-5" data-category="skin">
                <h3 class="category-title" data-aos="fade-right"><i class="fa-solid fa-spa"></i> Skin & Facial</h3>
                <div class="row">
                    <!-- Service 4 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="100">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 60 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Hydrating Facial">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Signature Hydrating Facial</h4>
                                    <span class="service-price">$120</span>
                                </div>
                                <p class="service-desc">Deeply moisturizing treatment restoring water balance to dry or dehydrated skin using hyaluronic acid.</p>
                                <div class="service-actions">
                                     <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Signature Hydrating Facial', '$120', '60 Min', 'https://images.pexels.com/photos/3764011/pexels-photo-3764011.jpeg?auto=compress&cs=tinysrgb&w=800', 'Deeply moisturizing treatment restoring water balance to dry or dehydrated skin using hyaluronic acid and botanical extracts.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                    <!-- Service 5 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="200">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 45 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Anti-Aging Facial">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Anti-Aging Treatment</h4>
                                    <span class="service-price">$150</span>
                                </div>
                                <p class="service-desc">Designed to slow the aging process, brighten skin, and reduce wrinkles utilizing collagen-boosting serums.</p>
                                <div class="service-actions">
                                    <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Anti-Aging Treatment', '$150', '45 Min', 'https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800', 'Designed to slow the aging process, brighten skin, and reduce wrinkles utilizing collagen-boosting serums.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Makeup & Nails -->
            <div class="row">
                <div class="col-lg-6 service-category mb-5" data-category="nails">
                    <h3 class="category-title" data-aos="fade-right"><i class="fa-solid fa-hand-sparkles"></i> Nail Care</h3>
                    <!-- Service 6 -->
                    <div class="service-card mb-4" data-aos="fade-up">
                        <div class="row g-0 h-100">
                            <div class="col-md-5">
                                <div class="service-img-wrapper h-100">
                                     <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 45 Min</div>
                                    <img src="https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Premium Manicure">
                                </div>
                            </div>
                            <div class="col-md-7">
                                <div class="service-card-body">
                                    <div class="service-header mb-1">
                                        <h4>Premium Manicure</h4>
                                        <span class="service-price">$45</span>
                                    </div>
                                    <p class="service-desc" style="font-size: 0.85rem;">Cuticle care, shaping, massage, and your choice of over 200 premium gel polish colors.</p>
                                    <div class="service-actions mt-2">
                                        <button class="btn-view py-1" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Premium Manicure', '$45', '45 Min', 'https://images.pexels.com/photos/3993448/pexels-photo-3993448.jpeg?auto=compress&cs=tinysrgb&w=800', 'Cuticle care, shaping, deep hand massage, and long-lasting premium gel polish.')">Details</button>
                                        <a href="#book" class="btn-book-sm py-1">Book Now</a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="col-lg-6 service-category mb-5" data-category="makeup">
                    <h3 class="category-title" data-aos="fade-right"><i class="fa-solid fa-paintbrush"></i> Makeup Studio</h3>
                    <!-- Service 7 -->
                    <div class="service-card mb-4" data-aos="fade-up" data-aos-delay="100">
                        <div class="row g-0 h-100">
                            <div class="col-md-5">
                                <div class="service-img-wrapper h-100">
                                    <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 90 Min</div>
                                    <img src="https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Bridal & HD Makeup">
                                </div>
                            </div>
                            <div class="col-md-7">
                                <div class="service-card-body">
                                    <div class="service-header mb-1">
                                        <h4>Bridal & HD Makeup</h4>
                                        <span class="service-price">$250</span>
                                    </div>
                                    <p class="service-desc" style="font-size: 0.85rem;">Flawless, photo-ready HD makeup application ensuring you look perfect on your big day.</p>
                                    <div class="service-actions mt-2">
                                        <button class="btn-view py-1" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Bridal & HD Makeup', '$250', '90 Min', 'https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800', 'Flawless, photo-ready HD makeup application ensuring you look perfect on your big day. Includes false lashes and setting spray.')">Details</button>
                                        <a href="#book" class="btn-book-sm py-1">Book Now</a>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Spa Services -->
            <div class="service-category mb-5" data-category="spa">
                <h3 class="category-title" data-aos="fade-right"><i class="fa-solid fa-leaf"></i> Spa & Relaxation</h3>
                <div class="row">
                    <!-- Service 8 -->
                    <div class="col-lg-4 col-md-6 mb-4" data-aos="fade-up" data-aos-delay="100">
                        <div class="service-card">
                            <div class="service-duration"><i class="fa-regular fa-clock me-1"></i> 60 Min</div>
                            <div class="service-img-wrapper">
                                <img src="https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800" alt="Aromatherapy Massage">
                            </div>
                            <div class="service-card-body">
                                <div class="service-header">
                                    <h4>Aromatherapy Massage</h4>
                                    <span class="service-price">$110</span>
                                </div>
                                <p class="service-desc">Full body Swedish massage utilizing essential oils to promote relaxation and relieve muscle tension.</p>
                                <div class="service-actions">
                                    <button class="btn-view" data-bs-toggle="modal" data-bs-target="#serviceModal" onclick="populateModal('Aromatherapy Massage', '$110', '60 Min', 'https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800', 'Full body Swedish massage utilizing custom-blended essential oils to promote deep relaxation, reduce stress, and relieve muscle tension.')">Details</button>
                                    <a href="#book" class="btn-book-sm">Book Now</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>

        </div>
    </section>

    <!-- Modal for Service Details -->
    <div class="modal fade" id="serviceModal" tabindex="-1" aria-hidden="true">
        <div class="modal-dialog modal-dialog-centered modal-lg">
            <div class="modal-content">
                <div class="modal-header">
                    <h4 class="modal-title mb-0" id="modalTitle">Service Name</h4>
                    <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
                </div>
                <div class="modal-body">
                    <img id="modalImg" src="" alt="Service" class="modal-img">
                    <div class="modal-details">
                        <div class="modal-price-box">
                            <div class="d-flex align-items-center gap-3">
                                <h3 id="modalPrice">$00</h3>
                                <span class="badge bg-secondary rounded-pill px-3 py-2" id="modalDuration"><i class="fa-regular fa-clock me-1"></i> 00 Min</span>
                            </div>
                            <a href="#book" class="btn btn-custom" onclick="document.querySelector('#serviceModal .btn-close').click()">Book Appointment</a>
                        </div>
                        <h5>Description</h5>
                        <p id="modalDesc" class="text-muted mb-4">Service description goes here.</p>
                        
                        <h5>Key Benefits</h5>
                        <ul class="benefit-list text-muted">
                            <li>Premium quality products used by experts</li>
                            <li>Personalized consultation prior to service</li>
                            <li>Long-lasting results and satisfaction guaranteed</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Booking Process -->
    <section class="bg-white" id="process">
        <div class="container pb-5">
            <div class="section-header" data-aos="fade-up">
                <h2>How It Works</h2>
                <div class="divider"></div>
                <p class="text-muted">Four simple steps to your new gorgeous look.</p>
            </div>
            
            <div class="row text-center mt-5">
                <div class="col-lg-3 col-md-6 process-step process-arrow" data-aos="fade-up" data-aos-delay="100">
                    <div class="process-icon"><i class="fa-solid fa-list-check"></i></div>
                    <h5>1. Choose Service</h5>
                    <p class="text-muted small">Browse our extensive menu of premium treatments.</p>
                </div>
                <div class="col-lg-3 col-md-6 process-step process-arrow" data-aos="fade-up" data-aos-delay="200">
                    <div class="process-icon"><i class="fa-regular fa-calendar-check"></i></div>
                    <h5>2. Book Appointment</h5>
                    <p class="text-muted small">Select your preferred date, time, and stylist.</p>
                </div>
                <div class="col-lg-3 col-md-6 process-step process-arrow" data-aos="fade-up" data-aos-delay="300">
                    <div class="process-icon"><i class="fa-solid fa-location-dot"></i></div>
                    <h5>3. Visit Salon</h5>
                    <p class="text-muted small">Arrive at our luxurious studio and relax.</p>
                </div>
                <div class="col-lg-3 col-md-6 process-step" data-aos="fade-up" data-aos-delay="400">
                    <div class="process-icon"><i class="fa-solid fa-sparkles"></i></div>
                    <h5>4. Enjoy Glamour</h5>
                    <p class="text-muted small">Walk out feeling confident, beautiful, and refreshed.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Animated Counters section -->
    <section class="stats-section text-center">
        <div class="container">
            <div class="row">
                <div class="col-md-3 col-6 mb-4 stat-item" data-aos="zoom-in" data-aos-delay="0">
                    <h3 class="counter" data-target="10">0</h3>
                    <p>Years Experience</p>
                </div>
                <div class="col-md-3 col-6 mb-4 stat-item" data-aos="zoom-in" data-aos-delay="100">
                    <h3 class="counter" data-target="3000">0</h3>
                    <p>Happy Clients</p>
                </div>
                <div class="col-md-3 col-6 mb-4 stat-item" data-aos="zoom-in" data-aos-delay="200">
                    <h3 class="counter" data-target="50">0</h3>
                    <p>Beauty Treatments</p>
                </div>
                <div class="col-md-3 col-6 mb-4 stat-item" data-aos="zoom-in" data-aos-delay="300">
                    <h3 class="counter" data-target="15">0</h3>
                    <p>Pro Stylists</p>
                </div>
            </div>
        </div>
    </section>


    <!-- FAQs -->
    <section class="bg-white" id="faq">
        <div class="container">
            <div class="section-header" data-aos="fade-up">
                <h2>Frequently Asked Questions</h2>
                <div class="divider"></div>
            </div>
            
            <div class="row justify-content-center">
                <div class="col-lg-8" data-aos="fade-up" data-aos-delay="100">
                    <div class="accordion" id="faqAccordion">
                        <div class="accordion-item">
                            <h2 class="accordion-header">
                                <button class="accordion-button" type="button" data-bs-toggle="collapse" data-bs-target="#faq1" aria-expanded="true">
                                    Do I need an appointment or do you take walk-ins?
                                </button>
                            </h2>
                            <div id="faq1" class="accordion-collapse collapse show" data-bs-parent="#faqAccordion">
                                <div class="accordion-body">
                                    While we do accommodate walk-ins when our schedule permits, we highly recommend booking an appointment in advance to ensure you receive your preferred time and stylist without waiting.
                                </div>
                            </div>
                        </div>
                        <div class="accordion-item">
                            <h2 class="accordion-header">
                                <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq2" aria-expanded="false">
                                    How long does a typical facial treatment take?
                                </button>
                            </h2>
                            <div id="faq2" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                <div class="accordion-body">
                                    Most of our standard facial treatments take between 45 to 60 minutes. Advanced or specialty facials may require up to 90 minutes. We recommend arriving 10 minutes prior to your appointment time.
                                </div>
                            </div>
                        </div>
                        <div class="accordion-item">
                            <h2 class="accordion-header">
                                <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq3" aria-expanded="false">
                                    What brand of hair color/products do you use?
                                </button>
                            </h2>
                            <div id="faq3" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                <div class="accordion-body">
                                    We exclusively use premium, industry-leading products from top brands. All of our color lines are low-ammonia or ammonia-free to protect the integrity of your hair.
                                </div>
                            </div>
                        </div>
                        <div class="accordion-item">
                            <h2 class="accordion-header">
                                <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#faq4" aria-expanded="false">
                                    How long does gel nail extension or nail art last?
                                </button>
                            </h2>
                            <div id="faq4" class="accordion-collapse collapse" data-bs-parent="#faqAccordion">
                                <div class="accordion-body">
                                    With proper care, our gel polish manicures typically last 2-3 weeks without chipping. Gel nail extensions can last 3-4 weeks before requiring a fill-in.
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- Call to Action Booking Area -->
    <section class="cta-booking" id="book">
        <div class="container" data-aos="zoom-in">
            <h2 class="mb-3">Ready for your Transformation?</h2>
            <p class="mb-5 text-muted mx-auto" style="max-width: 600px;">Book your appointment today and step into a world of elegance. Our expert team is ready to pamper you.</p>
            <div class="d-flex justify-content-center flex-wrap gap-3">
                <a href="#" class="btn btn-custom btn-lg"><i class="fa-regular fa-calendar-check me-2"></i>Book Online</a>
                <a href="#" class="btn btn-outline-custom btn-lg"><i class="fa-solid fa-phone me-2"></i>Call Now</a>
                <a href="#" class="btn btn-lg" style="background: #25d366; color: white; border-radius: 30px; font-weight: 600;"><i class="fa-brands fa-whatsapp me-2"></i>WhatsApp Chat</a>
            </div>
        </div>
    </section>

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

        // Filter Services via JS Display
        const filterBtns = document.querySelectorAll('.filter-btn');
        const categories = document.querySelectorAll('.service-category');

        filterBtns.forEach(btn => {{
            btn.addEventListener('click', () => {{
                filterBtns.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');

                const filter = btn.getAttribute('data-filter');
                
                categories.forEach(cat => {{
                    if(filter === 'all' || cat.getAttribute('data-category') === filter) {{
                        cat.style.display = 'block';
                    }} else {{
                        cat.style.display = 'none';
                    }}
                }});
                
                // Re-trigger AOS on visible elements to animate them back in
                AOS.refresh();
            }});
        }});

        // Modal Populate Function
        function populateModal(title, price, duration, imgSrc, desc) {{
            document.getElementById('modalTitle').textContent = title;
            document.getElementById('modalPrice').textContent = price;
            document.getElementById('modalDuration').innerHTML = `<i class="fa-regular fa-clock me-1"></i> ${{duration}}`;
            document.getElementById('modalImg').src = imgSrc;
            document.getElementById('modalDesc').textContent = desc;
        }}

        // Animated Counter (Triggers when in viewport)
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
    with open(m["services_page"], "w") as f:
        f.write(content)
    print(f"Generated {m['services_page']}")

