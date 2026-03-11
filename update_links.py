import re
import os

# 1. Update index.html overlays
def update_index():
    with open("index.html", "r") as f:
        content = f.read()
    
    for i in range(1, 13):
        # We look for the div containing the home and services links
        pattern = rf'(<a href="services{i}.html" target="_blank" class="btn btn-dark rounded-pill px-4 fw-bold"><i class="fa-solid fa-list"></i> Services</a>)\s*(<a href="gallery{i}.html" target="_blank" class="btn btn-outline-light rounded-pill px-4 fw-bold mt-2"><i class="fa-solid fa-camera-retro"></i> Gallery</a>)'
        
        # Add About link
        replacement = r'\1\n                \2\n                <a href="about' + str(i) + r'.html" target="_blank" class="btn btn-light rounded-pill px-4 fw-bold mt-2"><i class="fa-solid fa-info-circle"></i> About Us</a>'
        
        content = re.sub(pattern, replacement, content)
    
    with open("index.html", "w") as f:
        f.write(content)
    print("Updated index.html")

# 2. Update navbars in all demo/services/about/gallery files
def update_navbars():
    for i in range(1, 13):
        files = [f"demo{i}.html", f"services{i}.html", f"gallery{i}.html", f"about{i}.html"]
        for filename in files:
            if not os.path.exists(filename):
                continue
            with open(filename, "r") as f:
                content = f.read()
            
            # Ensure Home link is relative and correct
            content = content.replace(f'href="demo{i}.html"', f'href="demo{i}.html"') # Already correct mostly
            
            # Fix Services link
            content = content.replace(f'href="#services"', f'href="services{i}.html"')
            # Fix Gallery link
            content = content.replace(f'href="#gallery"', f'href="gallery{i}.html"')
            # Fix About link
            content = content.replace(f'href="#about"', f'href="about{i}.html"')
            
            # Specifically for services/gallery/about files created from templates
            # They might have hardcoded fragments in the nav
            content = content.replace(f'href="demo{i}.html#gallery"', f'href="gallery{i}.html"')
            content = content.replace(f'href="demo{i}.html#about"', f'href="about{i}.html"')
            content = content.replace(f'href="demo{i}.html#testimonials"', f'href="demo{i}.html#testimonials"')
            
            with open(filename, "w") as f:
                f.write(content)
    print("Updated navbars in all demo files")

if __name__ == "__main__":
    update_index()
    update_navbars()
