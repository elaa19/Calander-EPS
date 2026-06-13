import re

with open('src/App.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# Update parsing
old_parse = """      // 0: EP ID, 1: EP Name, 2: Opportunity Title, 3: Start Date, 4: End Date, 5: Status, 6: Country, 7: Gender
      if (i === 0 && row[0] === 'EP ID') continue; // skip header

      const nameStr = row[1] ? row[1].toString().trim() : "";
      const startDateStr = row[3] ? row[3].toString().trim() : "";
      const endDateStr = row[4] ? row[4].toString().trim() : "";
      const countryStr = row[6] ? row[6].toString().trim() : "";
      const genderStr = row[7] ? row[7].toString().trim() : "";"""

new_parse = """      // 0: EP ID, 1: EP Name, 2: Opportunity Title, 3: Start Date, 4: End Date, 5: Status, 6: Country, 7: Gender, 8: Programme
      if (i === 0 && row[0] === 'EP ID') continue; // skip header

      const nameStr = row[1] ? row[1].toString().trim() : "";
      const startDateStr = row[3] ? row[3].toString().trim() : "";
      const endDateStr = row[4] ? row[4].toString().trim() : "";
      const countryStr = row[6] ? row[6].toString().trim() : "";
      const genderStr = row[7] ? row[7].toString().trim() : "";
      const progStr = row[8] ? row[8].toString().trim() : "GV";"""

content = content.replace(old_parse, new_parse)

old_push = """          processedData.push({
            arrivalDate: arrivalDate,
            endDate: endDate,
            name: nameStr || 'Unknown EP',
            gender: (genderStr || '').toLowerCase().includes('f') ? 'Female' : 'Male',
            country: countryStr || 'Unknown'
          });"""

new_push = """          processedData.push({
            arrivalDate: arrivalDate,
            endDate: endDate,
            name: nameStr || 'Unknown EP',
            gender: (genderStr || '').toLowerCase().includes('f') ? 'Female' : 'Male',
            country: countryStr || 'Unknown',
            prog: progStr
          });"""

content = content.replace(old_push, new_push)

old_ui = """                            <h4 className="font-bold text-gray-700 text-lg leading-tight mb-1">{ep.name}</h4>
                            <div className="flex items-center gap-1.5 text-xs font-medium text-gray-500">
                              <MapPin className="w-3.5 h-3.5 text-gray-500" />
                              <span>{ep.country}</span>
                            </div>"""

new_ui = """                            <h4 className="font-bold text-gray-700 text-lg leading-tight mb-1">{ep.name}</h4>
                            <div className="flex items-center gap-2">
                              <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600 border border-gray-200 tracking-wide">{ep.prog}</span>
                              <div className="flex items-center gap-1 text-xs font-medium text-gray-500">
                                <MapPin className="w-3.5 h-3.5 text-gray-500" />
                                <span>{ep.country}</span>
                              </div>
                            </div>"""

content = content.replace(old_ui, new_ui)

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(content)
