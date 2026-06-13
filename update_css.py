import re

with open('src/index.css', 'r', encoding='utf-8') as f:
    css = f.read()

css = css.replace('--color-slate-900: #0B0F19;', '--color-slate-50: #f8fafc;')
css = css.replace('background-color: var(--color-slate-900);', 'background-color: var(--color-slate-50);')
css = css.replace('color: var(--color-slate-100);', 'color: #1e293b;') # slate-800

css = css.replace('background-color: #1E293B;', 'background-color: #e2e8f0;') # grid border
css = css.replace('border: 1px solid #1E293B;', 'border: 1px solid #e2e8f0;')
css = css.replace('background-color: #131B2F;', 'background-color: #ffffff;') # cell bg
css = css.replace('background-color: #162032;', 'background-color: #f8fafc;') # cell hover
css = css.replace('background-color: #0B0F19;', 'background-color: #f1f5f9;') # other month
css = css.replace('background-color: #1E293B; /* bar container bg */', 'background-color: #e2e8f0;')
css = css.replace('background-color: #1E293B;', 'background-color: #e2e8f0;') # some other 1E293B

with open('src/index.css', 'w', encoding='utf-8') as f:
    f.write(css)
