import json

def format_date(date_str):
    if not date_str:
        return "N/A"
    return date_str[:10]

with open('all_records.json') as f:
    data = json.load(f)

# Filter for "this summer" (e.g. May to September 2026)
summer_records = []
for d in data:
    sd = d.get('experience_start_date')
    if sd and sd.startswith('2026'):
        m = int(sd[5:7])
        if 5 <= m <= 9:  # May to September
            summer_records.append(d)

# Sort by start date
summer_records.sort(key=lambda x: x.get('experience_start_date', ''))

md = "# Summer 2026 Realizations\n\n"
md += "Here are the extracted applications for this summer (May - September 2026) based on your EXPA filters.\n\n"

md += "## Summary\n"
md += f"- **Total Records:** {len(summer_records)}\n"

genders = {}
countries = {}
for r in summer_records:
    p = r.get('person', {}) or {}
    g = p.get('gender') or 'Unknown'
    genders[g] = genders.get(g, 0) + 1
    
    c = p.get('home_mc', {}) or {}
    c_name = c.get('name') or 'Unknown'
    countries[c_name] = countries.get(c_name, 0) + 1

md += "- **By Gender:**\n"
for g, count in genders.items():
    md += f"  - {g}: {count}\n"

md += "- **By Country (From where):**\n"
for c, count in countries.items():
    md += f"  - {c}: {count}\n"

md += "\n## Details\n"
md += "| EP Name | Gender | Home LC (Country) | Opportunity Title | Start Date | End Date | Status |\n"
md += "|---|---|---|---|---|---|---|\n"

for r in summer_records:
    p = r.get('person') or {}
    opp = r.get('opportunity') or {}
    
    name = p.get('full_name') or 'N/A'
    gender = p.get('gender') or 'N/A'
    
    home_mc = (p.get('home_mc') or {}).get('name') or 'N/A'
    home_lc = (p.get('home_lc') or {}).get('name') or 'N/A'
    location = f"{home_lc} ({home_mc})"
    
    title = opp.get('title') or 'N/A'
    # Escape pipes for markdown table
    title = title.replace('|', '-')
    
    start = format_date(r.get('experience_start_date'))
    end = format_date(r.get('experience_end_date'))
    status = r.get('status', 'N/A')
    
    md += f"| {name} | {gender} | {location} | {title} | {start} | {end} | {status} |\n"

with open('summer_realizations_2026.md', 'w', encoding='utf-8') as f:
    f.write(md)
