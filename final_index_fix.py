import re

with open("index.html", "r") as f:
    content = f.read()

# 1. Update the CSS for img-overlay to handle multiple buttons better
css_pattern = r'\.img-overlay\s*\{[^}]+\}'
css_replacement = r'''.img-overlay {
            position: absolute;
            inset: 0;
            background: rgba(0, 0, 0, 0.7);
            display: flex;
            align-items: center;
            justify-content: center;
            opacity: 0;
            transition: all 0.3s ease;
            pading: 20px;
            backdrop-filter: blur(4px);
        }'''
content = re.sub(css_pattern, css_replacement, content)

# 2. Update the inner overlay content CSS
overlay_inner_pattern = r'\.img-overlay span\s*\{[^}]+\}'
overlay_inner_replacement = r'''.img-overlay .btn-group-vertical {
            transform: translateY(20px);
            transition: all 0.4s ease;
            width: 80%;
        }
        .mockup-card:hover .btn-group-vertical {
            transform: translateY(0);
        }'''
content = re.sub(overlay_inner_pattern, overlay_inner_replacement, content)

# 3. Replace the entire row content to ensure clean structure
# We'll re-generate the demo cards and replace the entire container content for safety
import os

demo_templates = ""
mockups_data = [
    ("Minimal & Elegant", "demo1.png", "https://images.pexels.com/photos/3993449/pexels-photo-3993449.jpeg?auto=compress&cs=tinysrgb&w=800", "Soft pink & charcoal accents"),
    ("Luxury Spa", "demo2.png", "https://images.pexels.com/photos/3356170/pexels-photo-3356170.jpeg?auto=compress&cs=tinysrgb&w=800", "Gold & black palette"),
    ("Friendly Local Salon", "demo3.png", "https://images.pexels.com/photos/3993212/pexels-photo-3993212.jpeg?auto=compress&cs=tinysrgb&w=800", "Warm pastel colors"),
    ("Modern Beauty Studio", "demo4.png", "https://images.pexels.com/photos/1326946/pexels-photo-1326946.jpeg?auto=compress&cs=tinysrgb&w=800", "Clean white layout, pink accents"),
    ("Rustic Organic Spa", "demo5.png", "https://images.pexels.com/photos/3757993/pexels-photo-3757993.jpeg?auto=compress&cs=tinysrgb&w=800", "Earthy green tones"),
    ("Chic Hair Salon", "demo6.png", "https://images.pexels.com/photos/3992870/pexels-photo-3992870.jpeg?auto=compress&cs=tinysrgb&w=800", "Soft beige tones, fashion-inspired"),
    ("Bold Barber Shop", "demo7.png", "https://images.pexels.com/photos/2040189/pexels-photo-2040189.jpeg?auto=compress&cs=tinysrgb&w=800", "Dark theme, red accents"),
    ("Organic Wellness Spa", "demo8.png", "https://images.pexels.com/photos/3764013/pexels-photo-3764013.jpeg?auto=compress&cs=tinysrgb&w=800", "Light green palette, calm feel"),
    ("Trendy Nail Bar", "demo9.png", "https://images.pexels.com/photos/887352/pexels-photo-887352.jpeg?auto=compress&cs=tinysrgb&w=800", "Bright neon accents"),
    ("Family Beauty Salon", "demo10.png", "https://images.pexels.com/photos/3993306/pexels-photo-3993306.jpeg?auto=compress&cs=tinysrgb&w=800", "Warm neutral colors"),
    ("Bridal Makeup Studio", "demo11.png", "https://images.pexels.com/photos/3762804/pexels-photo-3762804.jpeg?auto=compress&cs=tinysrgb&w=800", "Elegant purple & silver palette"),
    ("Creative Beauty Lab", "demo12.png", "https://images.pexels.com/photos/1721558/pexels-photo-1721558.jpeg?auto=compress&cs=tinysrgb&w=800", "Minimal white layout, gradient accents"),
]

for i, (title, img, fallback, desc) in enumerate(mockups_data, 1):
    delay = (i-1) % 3 * 100
    demo_templates += f'''
            <!-- Demo {i} -->
            <div class="col-lg-4 col-md-6" data-aos="fade-up" data-aos-delay="{delay}">
                <div class="mockup-card">
                    <span class="badge-custom">Demo {i}</span>
                    <div class="img-wrapper">
                        <img src="screenshots/{img}"
                            onerror="this.onerror=null; this.src='{fallback}';"
                            alt="{title}">
                        <div class="img-overlay">
                            <div class="btn-group-vertical w-75 gap-2">
                                <a href="demo{i}.html" target="_blank" class="btn btn-light rounded-pill fw-bold"><i class="fa-solid fa-eye"></i> Home</a>
                                <a href="services{i}.html" target="_blank" class="btn btn-dark rounded-pill fw-bold"><i class="fa-solid fa-list"></i> Services</a>
                                <a href="gallery{i}.html" target="_blank" class="btn btn-outline-light rounded-pill fw-bold"><i class="fa-solid fa-camera-retro"></i> Gallery</a>
                                <a href="about{i}.html" target="_blank" class="btn btn-light rounded-pill fw-bold"><i class="fa-solid fa-info-circle"></i> About Us</a>
                            </div>
                        </div>
                    </div>
                    <div class="card-body">
                        <h3 class="card-title">{title}</h3>
                        <p class="card-text">{desc}</p>
                    </div>
                </div>
            </div>'''

# Replace the row content
row_pattern = r'<div class="row">.*?</div>\s*</div>\s*<footer>'
# Note: This might be tricky with regex due to nested divs. Let's find unique start/end points.
start_marker = '<div class="row">'
end_marker = '</div>\s*</div>\s*<footer>'

# Actually, I'll just use string find/replace for the main body part
content_parts = content.split('<div class="row">', 1)
footer_parts = content_parts[1].split('<footer>', 1)

new_content = content_parts[0] + '<div class="row">' + demo_templates + '\n\n        </div>\n    </div>\n\n    <footer>' + footer_parts[1]

with open("index.html", "w") as f:
    f.write(new_content)
