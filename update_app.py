import re

with open('src/App.jsx', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add toggle state
content = content.replace(
    'const [error, setError] = useState(null);',
    'const [error, setError] = useState(null);\n  const [isArrivalsMode, setIsArrivalsMode] = useState(false);'
)

# 2. Update epsByDate logic
old_eps_logic = """
      // Safety check to prevent infinite loops if end date is somehow before arrival
      if (end < current) return;
      
      // Cap duration at 1 year max just in case of bad data
      const maxDays = 365;
      let days = 0;

      while (current <= end && days < maxDays) {
        const dateKey = `${current.getFullYear()}-${String(current.getMonth() + 1).padStart(2, '0')}-${String(current.getDate()).padStart(2, '0')}`;
        if (!map[dateKey]) map[dateKey] = [];
        map[dateKey].push(ep);
        
        current.setDate(current.getDate() + 1);
        days++;
      }
"""

new_eps_logic = """
      // Safety check to prevent infinite loops if end date is somehow before arrival
      if (end < current) return;
      
      if (isArrivalsMode) {
        const dateKey = `${current.getFullYear()}-${String(current.getMonth() + 1).padStart(2, '0')}-${String(current.getDate()).padStart(2, '0')}`;
        if (!map[dateKey]) map[dateKey] = [];
        map[dateKey].push(ep);
        return;
      }
      
      // Cap duration at 1 year max just in case of bad data
      const maxDays = 365;
      let days = 0;

      while (current <= end && days < maxDays) {
        const dateKey = `${current.getFullYear()}-${String(current.getMonth() + 1).padStart(2, '0')}-${String(current.getDate()).padStart(2, '0')}`;
        if (!map[dateKey]) map[dateKey] = [];
        map[dateKey].push(ep);
        
        current.setDate(current.getDate() + 1);
        days++;
      }
"""
content = content.replace(old_eps_logic, new_eps_logic)
content = content.replace('}, [epData]);', '}, [epData, isArrivalsMode]);')

# 3. Modify colors (Light theme)
content = content.replace('bg-[#0B0F19]', 'bg-slate-50')
content = content.replace('text-slate-100', 'text-slate-800')
content = content.replace('bg-[#131B2F]', 'bg-white')
content = content.replace('border-[#1E293B]', 'border-slate-200')
content = content.replace('bg-[#0F1524]', 'bg-slate-100/50')
content = content.replace('bg-[#162032]', 'bg-indigo-50')
content = content.replace('text-slate-400', 'text-slate-500')
content = content.replace('text-slate-200', 'text-slate-700')
content = content.replace('text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 via-purple-400 to-rose-400', 'text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 via-purple-600 to-rose-600')
content = content.replace('bg-[#1A233A]', 'bg-white')
content = content.replace('border-[#2A344A]', 'border-slate-200')

# 4. Modal and toggle UI
header_old = """
          <div>
            <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 via-purple-600 to-rose-600">
              Active EPs Calendar
            </h1>
            <p className="text-slate-500 text-sm mt-1 font-medium tracking-wide">Tracking Total Presence via Google Sheets</p>
          </div>
"""

header_new = """
          <div className="flex items-center gap-4">
            <img src="https://upload.wikimedia.org/wikipedia/commons/4/4b/AIESEC_Logo.png" alt="AIESEC Medina Logo" className="h-10 object-contain drop-shadow-sm" />
            <div>
              <h1 className="text-3xl font-bold text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 via-purple-600 to-rose-600">
                AIESEC Medina EP Calendar
              </h1>
              <p className="text-slate-500 text-sm mt-1 font-medium tracking-wide">Tracking Total Presence via Google Sheets</p>
            </div>
          </div>
"""
content = content.replace(header_old, header_new)

# Add toggle button next to refresh
refresh_old = """
          <button 
            onClick={fetchData} 
            className="flex items-center gap-2 px-5 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-lg transition-all duration-300 font-semibold shadow-[0_0_15px_rgba(79,70,229,0.3)] hover:shadow-[0_0_20px_rgba(79,70,229,0.5)]"
          >
            <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} /> 
            Refresh Data
          </button>
"""

refresh_new = """
          <div className="flex items-center gap-3">
            <button
              onClick={() => setIsArrivalsMode(!isArrivalsMode)}
              className={`flex items-center gap-2 px-4 py-2.5 rounded-lg transition-all duration-300 font-semibold border ${isArrivalsMode ? 'bg-rose-50 text-rose-600 border-rose-200 shadow-sm' : 'bg-white text-slate-600 border-slate-200 hover:bg-slate-50'}`}
            >
              {isArrivalsMode ? '📍 Arrivals Only' : '🗓️ Full Duration'}
            </button>
            <button 
              onClick={fetchData} 
              className="flex items-center gap-2 px-5 py-2.5 bg-indigo-600 hover:bg-indigo-500 text-white rounded-lg transition-all duration-300 font-semibold shadow-[0_0_15px_rgba(79,70,229,0.3)] hover:shadow-[0_0_20px_rgba(79,70,229,0.5)]"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} /> 
              Refresh Data
            </button>
          </div>
"""
content = content.replace(refresh_old, refresh_new)

with open('src/App.jsx', 'w', encoding='utf-8') as f:
    f.write(content)
