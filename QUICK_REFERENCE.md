# 📋 Quick Reference - Running Your Portfolio

## 🚀 Fastest Way to Run Everything

**Windows:**
```bash
QUICKSTART.bat
```

**Mac/Linux:**
```bash
bash QUICKSTART.sh
```

**Manual:**
```bash
pip install -r requirements.txt
python run_all_projects.py
```

---

## 📊 Run Individual Projects

### Project 1: Match Performance Analysis
```bash
cd afl-match-analysis
python match_analysis.py
```
⏱️ **Time:** ~30 seconds  
📊 **Outputs:** 2 PNG charts + insights.md

### Project 2: Player Performance Dashboard  
```bash
cd player-performance-dashboard
python player_dashboard.py
```
⏱️ **Time:** ~30 seconds  
📊 **Outputs:** 3 PNG charts + player rankings

### Project 3: Opposition Analysis
```bash
cd opposition-analysis-report
python match_preview_generator.py
```
⏱️ **Time:** ~30 seconds  
📊 **Outputs:** 1 PNG chart + match preview sample

---

## 📁 What Gets Created

All visualizations are **300 DPI** (publication quality):

```
Project 1:
  ✅ match_performance_analysis.png
  ✅ inside50_win_correlation.png

Project 2:
  ✅ player_performance_dashboard.png
  ✅ collingwood_top_players.png
  ✅ team_performance_comparison.png

Project 3:
  ✅ opposition_analysis_dashboard.png
```

---

## 🔍 Viewing Your Results

### After running, open these files:

**For Insights:**
- `afl-match-analysis/insights.md` - Key findings explained
- `player-performance-dashboard/README.md` - Player role guide
- `opposition-analysis-report/README.md` - Opposition framework

**For Visualizations:**
- Any `.png` file - High-quality charts
- Use in presentations immediately

---

## ⚙️ Customization

### Add New Data
1. Replace the `.csv` files in each project
2. Keep the same column structure
3. Run the scripts - they'll analyze your data

### Your Own Team
Update `opposition-analysis-report/opponent_database.csv`:
```csv
TeamName,Strength,Weakness,Avg_Clearances,Avg_Inside50,Avg_Disposals,Dominant_Player,Key_Weakness
YourTeam,Strength,Weakness,45,50,380,PlayerName,WeaknessDes
```

---

## 🎓 Key Insights to Remember

**Match Performance Analysis:**
- Inside 50s = most important stat
- Teams with 55+ Inside 50s win 100% of games
- All stats statistically significant (p<0.001)

**Player Performance:**
- Lachie Neale: Best overall (127.4 rating)
- Patrick Cripps: Most efficient (79.2%)
- Midfielders >> Defenders in rating

**Opposition Analysis:**
- Brisbane = VERY HIGH threat (72.8)
- Identify their weakness = exploitation opportunity
- Game plan differs by opponent type

---

## 📱 For Job Interviews

### Talking Points
1. "I analyze which stats drive wins using statistical validation"
2. "I profile players by role with performance benchmarks"
3. "I generate opposition scouting reports with tactical strategies"

### Show & Tell
- Pull up the PNG files
- Reference the insights.md for numbers
- Explain your methodology

### Scale Discussion
- "I could scale this to real-time game data"
- "Add injury/fatigue prediction models"
- "Build web dashboards with Streamlit"
- "Use machine learning for outcome prediction"

---

## 📞 Troubleshooting

**Issue:** "ModuleNotFoundError"  
**Fix:** `pip install pandas matplotlib numpy scipy`

**Issue:** Charts not saving  
**Fix:** Make sure directories exist  
**Try:** `mkdir -p afl-match-analysis/charts`

**Issue:** CSV not found  
**Fix:** Make sure you're in the right directory  
**Verify:** `cd afl-match-analysis` before running

**Issue:** Slow execution  
**Fix:** Normal - first run loads packages  
**Expected:** 2-3 minutes for all projects

---

## ✅ Verification Checklist

After running, you should have:
- [ ] 7 PNG visualization files
- [ ] 2 detailed README files  
- [ ] 1 insights.md file
- [ ] Console output showing analysis results
- [ ] No error messages

If everything checks out, your portfolio is ready to showcase! 🎉

---

## 🎯 Next Steps

1. ✅ Run the projects (this document)
2. ⏭️ Review the visualizations
3. ⏭️ Read the insights and READMEs
4. ⏭️ Upload to GitHub
5. ⏭️ Share in job applications
6. ⏭️ Prepare talking points for interviews

---

*Questions? Check the main README.md for full documentation.*
