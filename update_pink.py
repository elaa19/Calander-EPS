import re

# Update App.jsx
with open('src/App.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Female color (Teal #0CB9C1) with Pink (#ec4899)
content = content.replace('#0CB9C1', '#ec4899')

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(content)

# Update index.css
with open('src/index.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace Female bar color
css = css.replace('background-color: #0CB9C1;', 'background-color: #ec4899;')

with open('src/index.css', 'w', encoding='utf-8') as f:
    f.write(css)

