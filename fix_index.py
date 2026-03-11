import re

with open("index.html", "r") as f:
    content = f.read()

# Replace the single link with two links inside the overlay
for i in range(1, 13):
    overlay_start = f'demo{i}.html'
    
    # Replace the wrapping anchor tag to a div so clicks don't conflict
    pattern1 = f'<a href="demo{i}.html" class="mockup-card"(.*?)</a>'
    
    def replacer1(match):
        inner = match.group(1)
        # replace the overlay span with two proper buttons
        inner = inner.replace('<span><i class="fa-solid fa-eye"></i> Live Preview</span>', 
            f'''<div class="d-flex flex-column gap-2">
                <a href="demo{i}.html" target="_blank" class="btn btn-light rounded-pill px-4 fw-bold"><i class="fa-solid fa-eye"></i> Home</a>
                <a href="services{i}.html" target="_blank" class="btn btn-dark rounded-pill px-4 fw-bold"><i class="fa-solid fa-list"></i> Services</a>
            </div>''')
        return f'<div class="mockup-card"{inner}</div>'
        
    content = re.sub(pattern1, replacer1, content, flags=re.DOTALL)

with open("index.html", "w") as f:
    f.write(content)

