import os
import re

base_path = "/Users/m3air/Desktop/Files/django project/Freelancing/Restaurents/Universal Salon website design"

def fix_root_files():
    for filename in os.listdir(base_path):
        if filename.endswith(".html") and filename != "index.html": # index handled separately or we can just merge
            pass
    
    # Let's just merge them into one function for simplicity
    root_files = [f for f in os.listdir(base_path) if f.endswith(".html")]
    
    for root_file in root_files:
        file_path = os.path.join(base_path, root_file)
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        for i in range(1, 13):
            patterns = [
                f'demo{i}.html', f'services{i}.html', f'about{i}.html', 
                f'gallery{i}.html', f'testimonials{i}.html'
            ]
            
            for p in patterns:
                # Basic replacement for demo files in root pointing to subdirectory
                old_str = f'href="{p}"'
                new_str = f'href="demo {i}/{p}"'
                content = content.replace(old_str, new_str)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
    print(f"Fixed links in root files: {root_files}")

def fix_subdirectory_links():
    for i in range(1, 13):
        dir_name = f"demo {i}"
        dir_path = os.path.join(base_path, dir_name)
        
        if not os.path.exists(dir_path):
            continue
            
        print(f"Processing {dir_name}...")
        
        for filename in os.listdir(dir_path):
            if filename.endswith(".html"):
                file_path = os.path.join(dir_path, filename)
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                # 1. Navbar brand link: point back to root index
                # Matches <a class="navbar-brand" href="#"> or <a class="navbar-brand" href="index.html">
                # We want it to be ../index.html
                content = re.sub(r'class="navbar-brand" href="[^"]*"', 'class="navbar-brand" href="../index.html"', content)
                content = content.replace('href="index.html"', 'href="../index.html"')
                
                # 2. Hero buttons and other links that might point to index.html
                # (Already handled by the line above if it's a generic replace, but let's be safe)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)

if __name__ == "__main__":
    fix_root_files()
    fix_subdirectory_links()
    print("All links updated successfully.")
