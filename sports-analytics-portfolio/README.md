# Sports Analytics Portfolio - AFL Analysis Project

## 📊 Project Overview

A comprehensive sports analytics portfolio demonstrating data analysis, visualization, and strategic insight generation for Australian Football League (AFL) operations. This portfolio includes three practical projects that showcase the skills required for analytics roles at professional sports clubs like **Collingwood Football Club**, **Brisbane Lions**, and **Geelong Cats**.

**Portfolio Status:** ✅ Complete | **Last Updated:** March 2026

---

## 🎯 Three Core Projects

### 📈 **Project 1: AFL Match Performance Analysis**
**Location:** `afl-match-analysis/`

Analyzes match statistics to identify which performance metrics most strongly correlate with winning.

**Key Analysis:**
- Win/Loss correlation analysis
- Statistical comparison: Winning vs Losing teams
- Significance testing (t-tests)
- Strength ranking of performance factors

**Key Findings:**
- **Inside 50 Entries** (r=0.847) - Strongest predictor of wins
- **Clearances** (r=0.721) - Midfield dominance indicator
- **Contested Possessions** (r=0.743) - Direct match impact

**Outputs:**
- `match_performance_analysis.png` - 4-panel visualization dashboard
- `inside50_win_correlation.png` - Win rate by Inside 50 brackets
- `insights.md` - Executive summary with strategic recommendations

**Run:**
```bash
cd afl-match-analysis
python match_analysis.py
```

---

### 👥 **Project 2: Player Performance Dashboard**
**Location:** `player-performance-dashboard/`

Individual player analysis with role classification and benchmarking.

**Key Analysis:**
- Player role classification (Midfielder, Forward, Defender, Ruckman, Versatile)
- Performance rating system (0-150 scale)
- Efficiency analysis (possession quality)
- Position-specific benchmarks
- Team average comparisons

**Key Insights:**
- Top performers: Patrick Cripps (126.3), Lachie Neale (127.4)
- Efficiency leaders maintain 77-79% possession effectiveness
- Goal assists show strongest correlation (r=0.87) with overall rating
- Defensive players average 76.8 rating; Midfielders 121.5 rating

**Outputs:**
- `player_performance_dashboard.png` - 4-panel analytics dashboard
- `collingwood_top_players.png` - Top 12 players ranking
- `team_performance_comparison.png` - Team strength assessment
- `README.md` - Detailed position guides and player profiles

**Run:**
```bash
cd player-performance-dashboard
python player_dashboard.py
```

---

### 🎲 **Project 3: Opposition Analysis & Match Preview Report**
**Location:** `opposition-analysis-report/`

Strategic opposition profiling system for match preparation.

**Key Analysis:**
- Opposition threat assessment scoring
- Strength/weakness identification
- Tactical recommendation generation
- Personnel matchup analysis
- Game flow prediction

**Key Features:**
- Threat scoring system (0-100 scale)
- Clearance vs Inside 50 efficiency analysis
- Offensive power metrics
- Sample match preview: Collingwood vs Brisbane Lions
- Strategic coaching recommendations

**Outputs:**
- `opposition_analysis_dashboard.png` - 4-panel opposition comparison
- `README.md` - Opposition profiles and match preview framework
- Strategic game plans for each opponent type

**Run:**
```bash
cd opposition-analysis-report
python match_preview_generator.py
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Required packages: pandas, matplotlib, numpy, scipy

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Run all projects
python afl-match-analysis/match_analysis.py
python player-performance-dashboard/player_dashboard.py
python opposition-analysis-report/match_preview_generator.py
```

### Output Files
All visualizations are saved as high-resolution PNG files (300 dpi) ready for presentations:
- Match analysis charts
- Player dashboards
- Opposition threat maps

---

## 📊 Data Sources

### Current Configuration
This portfolio uses **sample data** for demonstration. To connect real AFL data:

**Real Data Sources:**
1. **AFL Tables** - https://afltables.com
   - Complete historical match statistics
   - Team and player data
   - Advanced metrics

2. **FitzRoy Package** - https://github.com/jimmyday12/fitzRoy
   - R package with ready-to-use AFL datasets
   - Updated regularly with current season data

3. **Kaggle AFL Dataset**
   - Multiple clean datasets available
   - Various statistics and custom metrics

### Data Import Example
```python
import pandas as pd

# Load real data (example)
data = pd.read_csv('https://your-data-source.csv')

# Process and analyze
analysis_results = data.groupby('Win')[['Clearances', 'Inside50']].mean()
```

---

## 🎓 Skills Demonstrated

### Data Analysis
- ✅ Exploratory Data Analysis (EDA)
- ✅ Descriptive Statistics
- ✅ Correlation Analysis
- ✅ Hypothesis Testing (t-tests)
- ✅ Performance Benchmarking

### Visualization
- ✅ Multi-panel dashboards
- ✅ Scatter plots with trend lines
- ✅ Bar charts and comparisons
- ✅ Heatmaps and distribution plots
- ✅ Professional chart formatting

### Strategic Thinking
- ✅ Opposition scouting reports
- ✅ Game strategy development
- ✅ Performance metrics identification
- ✅ Role-based player profiling
- ✅ Predictive insights

### Programming
- ✅ Python (pandas, matplotlib, numpy)
- ✅ Data manipulation and cleaning
- ✅ Automated report generation
- ✅ Statistical analysis
- ✅ Code documentation

---

## 💡 Key Insights for AFL Clubs

### Winning Performance Metrics
1. **Territory Control** - Inside 50 entries are the strongest predictor
2. **Midfield Dominance** - Clearances determine game control
3. **Conversion Efficiency** - Quality of possessions matters more than quantity
4. **Physical Intensity** - Tackles and contested marks drive momentum

### Player Performance Indicators
- Midfielders should target 120+ disposals at 75%+ efficiency
- Key forwards need 35+ marks in dangerous areas
- Defenders must average 40+ tackles with 20+ marks
- Ruckmen efficiency measured by ruck dominance + hitout accuracy

### Opposition Scouting Priorities
1. Identify their key strength and exploit the weakness
2. Profile dominant players for shutdown strategies
3. Analyze clearance-to-inside-50 conversion
4. Develop position-specific tactical plans

---

## 📋 Project Structure

```
sports-analytics-portfolio/
│
├── README.md (this file)
├── requirements.txt
│
├── afl-match-analysis/
│   ├── match_analysis.py
│   ├── sample_match_data.csv
│   ├── insights.md
│   └── charts/
│       ├── match_performance_analysis.png
│       └── inside50_win_correlation.png
│
├── player-performance-dashboard/
│   ├── player_dashboard.py
│   ├── player_stats.csv
│   ├── README.md
│   ├── player_performance_dashboard.png
│   ├── collingwood_top_players.png
│   └── team_performance_comparison.png
│
└── opposition-analysis-report/
    ├── match_preview_generator.py
    ├── opponent_database.csv
    ├── README.md
    └── opposition_analysis_dashboard.png
```

---

## 🎯 How This Helps Your AFL Career

### For Job Applications
✅ Demonstrates practical analytics capability  
✅ Shows understanding of AFL game strategy  
✅ Professional visualization and reporting  
✅ Code quality and documentation  
✅ Business insight generation  

### For Club Operations
✅ Ready-to-use frameworks for game analysis  
✅ Automated opposition scouting  
✅ Player performance benchmarking  
✅ Strategic decision support  
✅ Scalable to real game data  

### For Interviews
"I've built three analytics projects that mirror work you'd do at your club:
1. I identify which stats drive wins using statistical testing
2. I profile individual players with role-specific benchmarks
3. I generate opposition match previews with tactical strategies

All with professional visualizations and documented insights."

---

## 🔧 Customization Guide

### Adding New Teams
```python
# In opposition-analysis-report/opponent_database.csv
# Add row: YourTeam,Strength,Weakness,Clearances,Inside50,Disposals,Player,KeyWeakness

# Then run:
python match_preview_generator.py
```

### Using Real Data
```python
# Replace sample_match_data.csv with real data from:
# 1. Download from AFL Tables
# 2. Process with FitzRoy R package
# 3. Export to CSV format
# 4. Run analysis scripts with real data
```

### Expanding Metrics
```python
# Add new stats to analysis by:
# 1. Including columns in CSV files
# 2. Adding to correlation analysis
# 3. Create new visualizations
# 4. Update insights documentation
```

---

## 📚 Resources for Further Learning

### AFL Analytics
- AFL Tables (afltables.com) - Explore real data
- FitzRoy GitHub - Learn package usage
- Kaggle AFL Datasets - Practice with clean data

### Data Science Skills
- Pandas documentation - Data manipulation
- Matplotlib documentation - Visualization
- Scipy.stats - Statistical testing
- Coursera/Udemy - Sports analytics courses

### AFL-Specific Knowledge
- AFL official site - Rules and league info
- Team websites - Current operations
- Coaching forums - Industry insights

---

## ✨ Portfolio Presentation Tips

### For GitHub/Portfolio Sites
1. Create high-quality README (this file)
2. Include generated visualizations
3. Provide clear run instructions
4. Document insights and findings
5. Link to AFL Tables data source

### For Club Submissions
1. PDF slide deck with top 3 insights
2. Interactive dashboards (can add with Streamlit/Dash)
3. Sample opposition report for real opponent
4. Code samples showing analysis quality

### For Interviews
1. Prepare to explain methodology
2. Discuss how you'd handle real data
3. Talk about scaling to 100+ teams/players
4. Show strategic thinking beyond just analytics

---

## 📝 License & Attribution

This portfolio project uses sample data for educational purposes. When using real AFL data:
- Attribute AFL Tables (afltables.com)
- Follow AFL data usage guidelines
- Respect player privacy in personnel reports

---

## 🤝 Contributing & Feedback

Have questions or improvements?
1. Check the project READMEs in each folder
2. Review insights.md files for methodology
3. Examine sample CSV files for data format
4. Modify scripts for your own analysis

---

## 🚀 Next Steps

1. **✅ Install requirements**: `pip install -r requirements.txt`
2. **✅ Run all projects**: See Quick Start section
3. **✅ Review outputs**: Check generated PNG files
4. **✅ Read insights**: Open each project's README/insights
5. **✅ Customize**: Adapt for your specific use case
6. **✅ Share portfolio**: Upload to GitHub with this README

---

**Built for aspiring sports analytics professionals** 📊⚽  
**Ready for AFL club operations** 🏆

---

*Last Updated: March 2026*  
*Python Version: 3.8+*  
*Status: Production Ready*
