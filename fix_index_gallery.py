import re

with open("index.html", "r") as f:
    content = f.read()

# Replace the single link with two links inside the overlay
for i in range(1, 13):
    
    # Let's add the gallery button to the overlay
    pattern = f'<a href="services{i}.html" target="_blank" class="btn btn-dark rounded-pill px-4 fw-bold"><i class="fa-solid fa-list"></i> Services</a>'
    replacement = f'''<a href="services{i}.html" target="_blank" class="btn btn-dark rounded-pill px-4 fw-bold"><i class="fa-solid fa-list"></i> Services</a>
                <a href="gallery{i}.html" target="_blank" class="btn btn-outline-light rounded-pill px-4 fw-bold mt-2"><i class="fa-solid fa-camera-retro"></i> Gallery</a>'''
    
    content = content.replace(pattern, replacement)

# Also fix the links in demo*.html and services*.html to point to gallery*.html
for i in range(1, 13):
    # Fix demo files
    with open(f"demo{i}.html", "r") as f:
        demo_content = f.read()
    demo_content = demo_content.replace('<a class="nav-link" href="#gallery">Gallery</a>', f'<a class="nav-link" href="gallery{i}.html">Gallery</a>')
    with open(f"demo{i}.html", "w") as f:
        f.write(demo_content)
        
    # Fix services files
    with open(f"services{i}.html", "r") as f:
        services_content = f.read()
    services_content = services_content.replace(
        f'<li class="nav-item"><a class="nav-link" href="demo{i}.html#gallery">Gallery</a></li>', 
        f'<li class="nav-item"><a class="nav-link" href="gallery{i}.html">Gallery</a></li>'
    )
    with open(f"services{i}.html", "w") as f:
        f.write(services_content)

with open("index.html", "w") as f:
    f.write(content)

print("Fixed index.html, demo*.html, and services*.html links")
