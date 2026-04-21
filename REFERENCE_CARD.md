# 🚀 QUICK REFERENCE CARD

## Get Started in 3 Commands

```powershell
# 1. Install
pip install -r requirements.txt

# 2. Generate Forecasts
python main.py

# 3. Launch Dashboard
streamlit run app.py
```

**Dashboard opens at:** http://localhost:8501 ✨

---

## 📊 Dashboard Pages at a Glance

| Page | Purpose | Best For |
|------|---------|----------|
| **Dashboard Overview** | National stats + state details | Quick overview |
| **State Analysis** | Deep dive into one state | Performance analysis |
| **Forecasts** | 2025-2030 predictions | Future planning |
| **State Comparison** | Side-by-side comparison | Competitive analysis |
| **National Trends** | Macro perspective | Aggregate insights |

---

## 🎮 Controls

| Action | How |
|--------|-----|
| Select State | Use sidebar dropdown |
| Change Page | Use top menu buttons |
| Zoom Chart | Drag to select area |
| Reset Zoom | Double-click chart |
| Download Chart | Click camera icon |
| View Data | Hover over values |

---

## 📈 Key Metrics Explained

| Term | Meaning |
|------|---------|
| **Inclusion Index** | Financial inclusion score (0-100) |
| **Normalized** | Converted to 0-1 scale |
| **CAGR** | Compound Annual Growth Rate (%) |
| **Forecast** | AI prediction based on ARIMA model |
| **KPI** | Key Performance Indicator |

---

## 🔧 Common Tasks

### View State Performance
1. Select state in sidebar
2. Go to "State Analysis"
3. See strengths & weaknesses

### Compare States
1. Go to "State Comparison"
2. Select 2-5 states
3. See overlaid trends

### Check Forecasts
1. Go to "Forecasts"
2. Select state
3. See 2025-2030 predictions

### See National Trend
1. Go to "National Trends"
2. View average trend
3. See min/max bounds

### Export Data
- Click table → see download options
- Or use utility functions in `utils.py`

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `app.py` | Dashboard (run this) |
| `main.py` | ML model (run once) |
| `config.py` | Settings (edit this) |
| `utils.py` | Helper functions |
| `Inclusion data final.xlsx` | Input data |
| `final_inclusion_2030.xlsx` | Output data |

---

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| Module not found | `pip install streamlit` |
| No data showing | `python main.py` to generate files |
| Forecast errors | Check Excel file for missing data |
| Dashboard slow | Close other apps, clear cache |
| Port 8501 busy | `streamlit run app.py --server.port 8502` |

---

## 📚 Data Coverage

- **Historical**: 2018-2024 (7 years actual)
- **Forecast**: 2025-2030 (6 years predicted)
- **Total**: 13-year dataset
- **States**: All Indian states
- **Model**: ARIMA(1,1,1)

---

## 🎯 Quick Tips

✅ Use **Dashboard Overview** for quick insights  
✅ Use **State Analysis** to drill down  
✅ Use **Forecasts** for planning  
✅ Use **Comparison** to benchmark states  
✅ Use **National Trends** for big picture  

---

## 🔄 Update Workflow

**When new data arrives:**
1. Update `Inclusion data final.xlsx`
2. Run `python main.py`
3. Refresh browser (Ctrl+R)

---

## 📞 Help

- **Setup Help**: Read QUICKSTART.md
- **Full Guide**: Read README.md
- **Feature Guide**: Read PROJECT_SUMMARY.md
- **Setup Check**: Run SETUP_CHECKLIST.md

---

## 🎉 Now Run This:

```powershell
streamlit run app.py
```

**Enjoy your dashboard!** 🎊

---

*Keep this card handy for quick reference!*
