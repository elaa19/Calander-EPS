import re

# Update App.jsx
with open('src/App.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# Import the logo
if 'import medinaLogo' not in content:
    content = content.replace('import React', 'import medinaLogo from "./assets/media logo 1.png";\nimport React')

# Use the imported logo
content = content.replace('src="https://upload.wikimedia.org/wikipedia/commons/4/4b/AIESEC_Logo.png"', 'src={medinaLogo}')
content = content.replace('alt="AIESEC Medina Logo" className="h-10 object-contain drop-shadow-sm"', 'alt="Medina Logo" className="h-14 object-contain drop-shadow-sm"')

# Update colors in App.jsx to AIESEC branding
# AIESEC Blue: #037ef3, Teal: #0CB9C1, Orange: #F85A40
content = content.replace('text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 via-purple-600 to-rose-600', 'text-[#037ef3]')
content = content.replace('bg-indigo-600', 'bg-[#037ef3]')
content = content.replace('hover:bg-indigo-500', 'hover:bg-[#026bce]')
content = content.replace('shadow-[0_0_15px_rgba(79,70,229,0.3)]', 'shadow-[0_4px_14px_0_rgba(3,126,243,0.39)]')
content = content.replace('hover:shadow-[0_0_20px_rgba(79,70,229,0.5)]', 'hover:shadow-[0_6px_20px_rgba(3,126,243,0.23)]')

# Gender text and borders
# Male: Indigo to AIESEC Blue
content = content.replace('text-indigo-400', 'text-[#037ef3]')
content = content.replace('bg-indigo-500/10', 'bg-[#037ef3]/10')
content = content.replace('border-indigo-500/20', 'border-[#037ef3]/20')
content = content.replace('border-indigo-500/30', 'border-[#037ef3]/30')
content = content.replace('bg-indigo-500', 'bg-[#037ef3]')
content = content.replace('shadow-[0_0_12px_rgba(99,102,241,0.6)]', 'shadow-[0_0_12px_rgba(3,126,243,0.6)]')

# Female: Rose to AIESEC Teal
content = content.replace('text-rose-400', 'text-[#0CB9C1]')
content = content.replace('bg-rose-500/10', 'bg-[#0CB9C1]/10')
content = content.replace('border-rose-500/20', 'border-[#0CB9C1]/20')
content = content.replace('bg-rose-500', 'bg-[#0CB9C1]')
content = content.replace('shadow-[0_0_12px_rgba(244,63,94,0.6)]', 'shadow-[0_0_12px_rgba(12,185,193,0.6)]')

# Arrivals toggle
content = content.replace('bg-rose-50', 'bg-[#0CB9C1]/10')
content = content.replace('text-rose-600', 'text-[#0CB9C1]')
content = content.replace('border-rose-200', 'border-[#0CB9C1]/30')

# Text Slate
content = content.replace('text-slate-500', 'text-gray-500')
content = content.replace('text-slate-800', 'text-gray-800')
content = content.replace('text-slate-700', 'text-gray-700')
content = content.replace('text-slate-600', 'text-gray-600')

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(content)

# Update index.css
with open('src/index.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Use clean light grey backgrounds and AIESEC colors
css = css.replace('--color-slate-50: #f8fafc;', '--color-slate-50: #f4f6f8;')
css = css.replace('background-color: var(--color-slate-50);', 'background-color: #f4f6f8;')
css = css.replace('background-color: #e2e8f0;', 'background-color: #e5e7eb;') # grid border
css = css.replace('border: 1px solid #e2e8f0;', 'border: 1px solid #e5e7eb;')
css = css.replace('background-color: #ffffff;', 'background-color: #ffffff;') # cell bg
css = css.replace('background-color: #f8fafc;', 'background-color: #f9fafb;') # cell hover
css = css.replace('background-color: #f1f5f9;', 'background-color: #f3f4f6;') # other month
css = css.replace('background-color: #6366f1;', 'background-color: #037ef3;') # bar male
css = css.replace('background-color: #f43f5e;', 'background-color: #0CB9C1;') # bar female

with open('src/index.css', 'w', encoding='utf-8') as f:
    f.write(css)

