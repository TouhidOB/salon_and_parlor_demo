import re
import os

base_path = "/Users/m3air/Desktop/Files/django project/Freelancing/Restaurents/Universal Salon website design"
index_path = os.path.join(base_path, "index.html")

with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update the CSS to make the single button look good centered
# Search for the overlay CSS and tweak it if needed
css_search = r'\.img-overlay .btn-group-vertical \{[^}]+\}'
css_replace = r'''.img-overlay .single-link {
            transform: translateY(20px);
            transition: all 0.4s ease;
            width: 70%;
        }
        .mockup-card:hover .single-link {
            transform: translateY(0);
        }'''
content = re.sub(css_search, css_replace, content)

# 2. Re-generate the cards with only one link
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

demo_templates = ""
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
                            <a href="demo {i}/demo{i}.html" target="_blank" class="btn btn-light rounded-pill fw-bold single-link">
                                <i class="fa-solid fa-rocket me-2"></i> View Demo
                            </a>
                        </div>
                    </div>
                    <div class="card-body">
                        <h3 class="card-title">{title}</h3>
                        <p class="card-text">{desc}</p>
                    </div>
                </div>
            </div>'''

# Split by the row and replace
parts = content.split('<div class="row">', 1)
end_parts = parts[1].split('<footer>', 1)

new_content = parts[0] + '<div class="row">' + demo_templates + '\n\n        </div>\n    </div>\n\n    <footer>' + end_parts[1]

with open(index_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("Simplified index.html successfully.")
