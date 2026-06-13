import medinaLogo from "./assets/media logo 1.png";
import React, { useState, useEffect, useMemo } from "react";
import Papa from "papaparse";
import { ChevronLeft, ChevronRight, RefreshCw, MapPin, X, Loader2, AlertTriangle, CalendarDays } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";

const CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTkdmPs0s4TMEL3iUIESRhzdTjy2xTMslvRPeQnMscDexeTckqe3LtghMJGqrSIYXsycMU05HqV-ocs/pub?output=csv";

const MALE_ICON = "https://cdn-icons-png.flaticon.com/512/727/727399.png";
const FEMALE_ICON = "https://cdn-icons-png.flaticon.com/512/727/727393.png";

function App() {
  const [epData, setEpData] = useState([]);
  const [currentDate, setCurrentDate] = useState(new Date());
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [isArrivalsMode, setIsArrivalsMode] = useState(false);

  // Modal State
  const [modalOpen, setModalOpen] = useState(false);
  const [selectedDate, setSelectedDate] = useState(null);
  const [selectedEps, setSelectedEps] = useState([]);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = () => {
    setLoading(true);
    setError(null);
    const fetchUrl = `${CSV_URL}&t=${new Date().getTime()}`;

    Papa.parse(fetchUrl, {
      download: true,
      header: false,
      skipEmptyLines: true,
      complete: function (results) {
        processData(results.data);
      },
      error: function (err) {
        console.error("PapaParse Error:", err);
        setError("Failed to fetch or parse the CSV data. Make sure the link is correct and published.");
        setLoading(false);
      }
    });
  };

  const processData = (data) => {
    if (!data || data.length === 0) {
      setEpData([]);
      setLoading(false);
      return;
    }

    const processedData = [];
    let currentYear = new Date().getFullYear(); // fallback

    for (let i = 0; i < data.length; i++) {
      const row = data[i];
      // Index Mapping for new EXPA sheet
      // 0: EP ID, 1: EP Name, 2: Opportunity Title, 3: Start Date, 4: End Date, 5: Status, 6: Country, 7: Gender, 8: Programme
      if (i === 0 && row[0] === 'EP ID') continue; // skip header

      const nameStr = row[1] ? row[1].toString().trim() : "";
      const startDateStr = row[3] ? row[3].toString().trim() : "";
      const endDateStr = row[4] ? row[4].toString().trim() : "";
      const countryStr = row[6] ? row[6].toString().trim() : "";
      const genderStr = row[7] ? row[7].toString().trim() : "";
      const progStr = row[8] ? row[8].toString().trim() : "GV";

      if (startDateStr) {
        const arrivalDate = new Date(startDateStr);
        let endDate = new Date(endDateStr);

        if (!isNaN(arrivalDate.getTime())) {
          // If endDate is invalid or missing, fallback to arrivalDate so they at least appear on arrival day
          if (isNaN(endDate.getTime())) {
             endDate = new Date(arrivalDate);
          }

          processedData.push({
            arrivalDate: arrivalDate,
            endDate: endDate,
            name: nameStr || 'Unknown EP',
            gender: (genderStr || '').toLowerCase().includes('f') ? 'Female' : 'Male',
            country: countryStr || 'Unknown',
            prog: progStr
          });
        }
      }
    }

    setEpData(processedData);
    setLoading(false);
  };

  const handlePrevMonth = () => {
    setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() - 1, 1));
  };

  const handleNextMonth = () => {
    setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() + 1, 1));
  };

  const openModal = (dateStr, eps) => {
    setSelectedDate(new Date(dateStr));
    setSelectedEps(eps);
    setModalOpen(true);
  };

  const closeModal = () => {
    setModalOpen(false);
  };

  // Calculate EPs present on each date
  const epsByDate = useMemo(() => {
    const map = {};
    epData.forEach((ep) => {
      let current = new Date(ep.arrivalDate);
      const end = new Date(ep.endDate);
      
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
    });
    return map;
  }, [epData, isArrivalsMode]);

  const renderCalendar = () => {
    const year = currentDate.getFullYear();
    const month = currentDate.getMonth();
    const firstDay = new Date(year, month, 1);
    const lastDay = new Date(year, month + 1, 0);
    const startingDayIndex = firstDay.getDay();
    const prevMonthLastDay = new Date(year, month, 0).getDate();

    const cells = [];
    const totalCells = 42;
    let currentDay = 1;
    let nextMonthDay = 1;

    for (let i = 0; i < totalCells; i++) {
      let cellDateStr = '';
      let displayDay = '';
      let isCurrentMonth = true;

      if (i < startingDayIndex) {
        isCurrentMonth = false;
        displayDay = prevMonthLastDay - startingDayIndex + i + 1;
        const prevM = month === 0 ? 11 : month - 1;
        const prevY = month === 0 ? year - 1 : year;
        cellDateStr = `${prevY}-${String(prevM + 1).padStart(2, '0')}-${String(displayDay).padStart(2, '0')}`;
      } else if (currentDay <= lastDay.getDate()) {
        displayDay = currentDay;
        cellDateStr = `${year}-${String(month + 1).padStart(2, '0')}-${String(displayDay).padStart(2, '0')}`;
        currentDay++;
      } else {
        isCurrentMonth = false;
        displayDay = nextMonthDay;
        const nextM = month === 11 ? 0 : month + 1;
        const nextY = month === 11 ? year + 1 : year;
        cellDateStr = `${nextY}-${String(nextM + 1).padStart(2, '0')}-${String(displayDay).padStart(2, '0')}`;
        nextMonthDay++;
      }

      const today = new Date();
      const isToday = isCurrentMonth && displayDay === today.getDate() && month === today.getMonth() && year === today.getFullYear();
      const dayEps = epsByDate[cellDateStr] || [];
      const totalEps = dayEps.length;
      const maleCount = dayEps.filter((ep) => ep.gender === 'Male').length;
      const femaleCount = dayEps.filter((ep) => ep.gender === 'Female').length;

      cells.push(
        <div
          key={i}
          onClick={() => { if (totalEps > 0) openModal(cellDateStr, dayEps); }}
          className={`calendar-cell flex flex-col group ${!isCurrentMonth ? 'other-month' : ''} ${isToday ? 'ring-2 ring-inset ring-indigo-500 bg-indigo-50' : ''}`}
        >
          <div className="flex justify-between items-start mb-2">
            <span className={`text-sm font-medium w-7 h-7 flex items-center justify-center rounded-full ${isToday ? 'bg-[#037ef3] text-white shadow-lg shadow-indigo-500/40' : 'text-gray-500'}`}>
              {displayDay}
            </span>
            {totalEps > 0 && (
              <span className="bg-white text-indigo-300 text-xs font-bold px-2 py-1 rounded-md border border-slate-200 shadow-sm">
                {totalEps} EP{totalEps > 1 ? 's' : ''}
              </span>
            )}
          </div>

          {totalEps > 0 ? (
            <>
              <div className="bar-container">
                {maleCount > 0 && <div className="bar-male" style={{ width: `${(maleCount / totalEps) * 100}%` }} title={`${maleCount} Male`} />}
                {femaleCount > 0 && <div className="bar-female" style={{ width: `${(femaleCount / totalEps) * 100}%` }} title={`${femaleCount} Female`} />}
              </div>
              <div className="text-xs text-gray-500 mt-3 flex justify-between font-medium">
                {maleCount > 0 && (
                  <div className="flex items-center gap-1.5 text-[#037ef3] bg-[#037ef3]/10 px-1.5 py-0.5 rounded">
                    <img src={MALE_ICON} alt="M" className="w-3 h-3 opacity-80" />
                    {maleCount}
                  </div>
                )}
                {femaleCount > 0 && (
                  <div className="flex items-center gap-1.5 text-[#ec4899] bg-[#ec4899]/10 px-1.5 py-0.5 rounded">
                    <img src={FEMALE_ICON} alt="F" className="w-3 h-3 opacity-80" />
                    {femaleCount}
                  </div>
                )}
              </div>
            </>
          ) : (
            <div className="flex-grow flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
              <span className="text-xs text-gray-600 font-medium tracking-wide">NO EPS</span>
            </div>
          )}
        </div>
      );
    }
    return cells;
  };

  return (
    <div className="min-h-screen p-4 md:p-8 bg-slate-50 text-gray-800 font-sans selection:bg-[#037ef3]/30">
      <div className="max-w-6xl mx-auto">
        <header className="mb-8 flex flex-col md:flex-row justify-between items-center gap-4">
          <div className="flex items-center gap-4">
            <img src={medinaLogo} alt="Medina Logo" className="h-14 object-contain drop-shadow-sm" />
            <div>
              <h1 className="text-3xl font-bold text-[#037ef3]">
                AIESEC Medina EP Calendar
              </h1>
              <p className="text-gray-500 text-sm mt-1 font-medium tracking-wide">Tracking Total Presence via Google Sheets</p>
            </div>
          </div>
          
          <div className="flex items-center gap-4 bg-white p-2 rounded-lg border border-slate-200 shadow-lg">
            <button onClick={handlePrevMonth} className="p-2 hover:bg-[#1E293B] rounded-md transition-colors text-gray-500 hover:text-white">
              <ChevronLeft className="w-5 h-5" />
            </button>
            <h2 className="text-xl font-semibold w-40 text-center tracking-wide text-gray-700">
              {new Intl.DateTimeFormat('en-US', { month: 'long', year: 'numeric' }).format(currentDate)}
            </h2>
            <button onClick={handleNextMonth} className="p-2 hover:bg-[#1E293B] rounded-md transition-colors text-gray-500 hover:text-white">
              <ChevronRight className="w-5 h-5" />
            </button>
          </div>
          
          <div className="flex items-center gap-3">
            <button
              onClick={() => setIsArrivalsMode(!isArrivalsMode)}
              className={`flex items-center gap-2 px-4 py-2.5 rounded-lg transition-all duration-300 font-semibold border ${isArrivalsMode ? 'bg-[#ec4899]/10 text-[#ec4899] border-[#ec4899]/30 shadow-sm' : 'bg-white text-gray-600 border-slate-200 hover:bg-slate-50'}`}
            >
              {isArrivalsMode ? '📍 Arrivals Only' : '🗓️ Full Duration'}
            </button>
            <button 
              onClick={fetchData} 
              className="flex items-center gap-2 px-5 py-2.5 bg-[#037ef3] hover:bg-[#026bce] text-white rounded-lg transition-all duration-300 font-semibold shadow-[0_4px_14px_0_rgba(3,126,243,0.39)] hover:shadow-[0_6px_20px_rgba(3,126,243,0.23)]"
            >
              <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} /> 
              Refresh Data
            </button>
          </div>
        </header>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-32 text-gray-500">
            <Loader2 className="w-12 h-12 animate-spin text-indigo-500 mb-6" />
            <p className="font-medium tracking-wide">Syncing EP Data...</p>
          </div>
        ) : error ? (
          <div className="flex flex-col items-center justify-center py-32 text-[#ec4899]">
            <AlertTriangle className="w-14 h-14 mb-6 opacity-80" />
            <p className="font-medium">{error}</p>
          </div>
        ) : (
          <motion.div 
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="rounded-2xl overflow-hidden border border-slate-200 shadow-2xl bg-white"
          >
            <div className="grid grid-cols-7 bg-slate-100/50 border-b border-slate-200">
              {['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map(day => (
                <div key={day} className="py-4 text-center text-xs font-bold text-gray-500 uppercase tracking-widest">
                  {day}
                </div>
              ))}
            </div>
            <div className="calendar-grid">
              {renderCalendar()}
            </div>
          </motion.div>
        )}

        <div className="mt-8 flex items-center justify-center gap-8 text-sm font-semibold tracking-wide text-gray-500">
          <div className="flex items-center gap-3">
            <div className="w-4 h-4 rounded-full bg-[#037ef3] shadow-[0_0_12px_rgba(3,126,243,0.6)]"></div>
            <span>MALE EPs</span>
          </div>
          <div className="flex items-center gap-3">
            <div className="w-4 h-4 rounded-full bg-[#ec4899] shadow-[0_0_12px_rgba(12,185,193,0.6)]"></div>
            <span>FEMALE EPs</span>
          </div>
        </div>
      </div>

      <AnimatePresence>
        {modalOpen && (
          <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="absolute inset-0 bg-slate-50/80 backdrop-blur-md"
              onClick={closeModal}
            />
            <motion.div 
              initial={{ opacity: 0, scale: 0.95, y: 20 }}
              animate={{ opacity: 1, scale: 1, y: 0 }}
              exit={{ opacity: 0, scale: 0.95, y: 20 }}
              className="relative bg-white border border-slate-200 rounded-2xl w-full max-w-lg shadow-[0_0_40px_rgba(0,0,0,0.5)] flex flex-col max-h-[85vh] overflow-hidden"
            >
              <div className="flex justify-between items-center p-6 bg-slate-100/50 border-b border-slate-200">
                <div className="flex items-center gap-3">
                  <CalendarDays className="w-6 h-6 text-[#037ef3]" />
                  <h3 className="text-xl font-bold text-gray-800">
                    {selectedDate && new Intl.DateTimeFormat('en-US', { weekday: 'long', month: 'long', day: 'numeric' }).format(selectedDate)}
                  </h3>
                </div>
                <button onClick={closeModal} className="text-gray-500 hover:text-white transition-colors p-1.5 rounded-lg hover:bg-[#1E293B]">
                  <X className="w-5 h-5" />
                </button>
              </div>
              <div className="p-6 overflow-y-auto custom-scrollbar">
                {selectedEps.length === 0 ? (
                  <p className="text-gray-500 text-center py-4 font-medium">No EP data for this date.</p>
                ) : (
                  <div className="flex flex-col gap-4">
                    {selectedEps.map((ep, idx) => (
                      <motion.div 
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: idx * 0.05 }}
                        key={idx} 
                        className="bg-slate-50 p-4 rounded-xl border border-slate-200 flex justify-between items-center hover:border-[#037ef3]/30 transition-colors"
                      >
                        <div className="flex items-center gap-4">
                          <div className={`w-12 h-12 rounded-xl flex items-center justify-center border shadow-inner ${ep.gender === 'Female' ? 'bg-[#ec4899]/10 border-[#ec4899]/20' : 'bg-[#037ef3]/10 border-[#037ef3]/20'}`}>
                            <img 
                              src={ep.gender === 'Female' ? FEMALE_ICON : MALE_ICON} 
                              alt={ep.gender} 
                              className="w-7 h-7 drop-shadow-md"
                            />
                          </div>
                          <div>
                            <h4 className="font-bold text-gray-700 text-lg leading-tight mb-1">{ep.name}</h4>
                            <div className="flex items-center gap-2">
                              <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-gray-100 text-gray-600 border border-gray-200 tracking-wide">{ep.prog}</span>
                              <div className="flex items-center gap-1 text-xs font-medium text-gray-500">
                                <MapPin className="w-3.5 h-3.5 text-gray-500" />
                                <span>{ep.country}</span>
                              </div>
                            </div>
                          </div>
                        </div>
                        <div className={`text-xs font-bold px-3 py-1.5 rounded-lg border uppercase tracking-wider ${ep.gender === 'Female' ? 'bg-[#ec4899]/10 text-[#ec4899] border-[#ec4899]/20' : 'bg-[#037ef3]/10 text-[#037ef3] border-[#037ef3]/20'}`}>
                          {ep.gender}
                        </div>
                      </motion.div>
                    ))}
                  </div>
                )}
              </div>
            </motion.div>
          </div>
        )}
      </AnimatePresence>
    </div>
  );
}

export default App;
