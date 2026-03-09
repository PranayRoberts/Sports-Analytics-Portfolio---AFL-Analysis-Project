"""
Opposition Analysis & Match Preview Report Generator
Analyzes opponent teams and generates strategic match previews
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

# Load opponent data
opponents = pd.read_csv("opponent_database.csv")

print("=" * 80)
print("Opposition Analysis System")
print("=" * 80)
print(f"\nOpponents Profiled: {len(opponents)}")
print(f"Last Updated: {datetime.now().strftime('%B %d, %Y')}\n")

# ============================================================================
# OPPONENT RANKING ANALYSIS
# ============================================================================
print("Opposition Threat Assessment")
print("-" * 80)

# Aggregate threat score
opponents['Threat_Score'] = (
    (opponents['Avg_Clearances'] / opponents['Avg_Clearances'].max()) * 25 +
    (opponents['Avg_Inside50'] / opponents['Avg_Inside50'].max()) * 25 +
    (opponents['Avg_Disposals'] / opponents['Avg_Disposals'].max()) * 25
)

threat_ranking = opponents.sort_values('Threat_Score', ascending=False)[['Opponent', 'Strength', 'Weakness', 'Threat_Score']]
for idx, (i, row) in enumerate(threat_ranking.iterrows(), 1):
    threat_level = "VERY HIGH" if row['Threat_Score'] > 72 else "HIGH" if row['Threat_Score'] > 65 else "MEDIUM" if row['Threat_Score'] > 58 else "LOW"
    print(f"{idx:2}. {row['Opponent']:20} | Threat: {row['Threat_Score']:5.1f} ({threat_level:10}) | Strength: {row['Strength']}")

# ============================================================================
# STRENGTH/WEAKNESS BREAKDOWN
# ============================================================================
print("\nStrength/Weakness Breakdown")
print("-" * 80)

strengths = opponents['Strength'].value_counts()
print("\nCommon Team Strengths:")
for strength, count in strengths.items():
    teams = opponents[opponents['Strength'] == strength]['Opponent'].tolist()
    print(f"  • {strength}: {count} teams ({', '.join(teams)})")

weaknesses = opponents['Weakness'].value_counts()
print("\nCommon Team Weaknesses:")
for weakness, count in weaknesses.items():
    teams = opponents[opponents['Weakness'] == weakness]['Opponent'].tolist()
    print(f"  • {weakness}: {count} teams ({', '.join(teams[:3])}{'...' if len(teams) > 3 else ''})")

brisane = opponents[opponents['Opponent'] == 'Brisbane Lions'].iloc[0]
print(f"""
OPPOSITION: {brisane['Opponent'].upper()}
Threat Level: VERY HIGH
Key Player: {brisane['Dominant_Player']}

OFFENSIVE STATS:
Average Clearances: {brisane['Avg_Clearances']:.0f} per game
Average Inside 50s: {brisane['Avg_Inside50']:.0f} per game
Total Disposals: {brisane['Avg_Disposals']:.0f} per game

STRENGTH: {brisane['Strength']}
- Dominates midfield with high clearance output
- Transition speed into forward 50 is elite
- Controls possession flow

WEAKNESS: {brisane['Key_Weakness']}
- Can be turnover-prone in transition
- Defensive recovery inconsistent after turnovers
- Exploitable by aggressive pressure

---

COLLINGWOOD GAME PLAN:

DEFENSE:
1. Midfield Pressure
   - Apply pressure at stoppages to disrupt movement
   - Limit Neale's disposal output
   - Force defensive transitions

2. Transition Defense
   - Position for quick counter-attacks
   - Brisbane turnovers create scoring opportunities

OFFENSE:
1. Territory Control
   - Target 52+ Inside 50 entries
   - Force Brisbane defensive structures deep

2. Clearance Battles
   - Control ruck contests to reduce Brisbane dominance
   - Win cleaner possessions from stoppage

---

KEY MATCHUPS:
- Taylor Adams vs Lachie Neale (midfield control)
- Brodie Grundy vs Harris Andrews (ruck dominance)
- Jack Ginnivan (forward pressure)

---

PREDICTED GAME FLOW:

Q1: Brisbane advantages from possession dominance
    Collingwood absorbs pressure, stays disciplined

Q2: Collingwood finds defensive rhythm
    Converts turnovers into scoring opportunities
    Midfield gets traction

Q3: Key Quarter
    Brisbane pushes hard in third quarter
    Collingwood opportunity to assert via forward pressure

Q4: Final Quarter
    Tests Collingwood's fitness and set-up plays
    If within scoring range, strong finish likely

WIN FACTORS:
- Create 15+ turnovers
- Limit Neale's influence to <120 disposals
- Achieve Inside 50 efficiency >65%
""")

# ============================================================================
# COMPARABLE OPPONENTS
# ============================================================================
print("\n\nOpposition Similarity Analysis")
print("-" * 80)

collingwood_profile = pd.Series({
    'Avg_Clearances': 47,
    'Avg_Inside50': 52,
    'Avg_Disposals': 380
})

opponents['Similarity'] = (
    abs(opponents['Avg_Clearances'] - collingwood_profile['Avg_Clearances']) +
    abs(opponents['Avg_Inside50'] - collingwood_profile['Avg_Inside50']) +
    abs(opponents['Avg_Disposals'] - collingwood_profile['Avg_Disposals']) / 50
)

similar = opponents.nsmallest(3, 'Similarity')[['Opponent', 'Similarity', 'Strength']]
print("\nOpponents Most Similar to Collingwood (playstyle-wise):")
for idx, row in similar.iterrows():
    print(f"  • {row['Opponent']:20} | Similarity Score: {row['Similarity']:.1f} | Type: {row['Strength']}")

# ============================================================================
# SEASON TRENDS
# ============================================================================
print("\nAttack/Defense Metrics")
print("-" * 80)

opponents['Offensive_Power'] = opponents['Avg_Inside50'] / opponents['Avg_Clearances']
opponents['Ball_Control'] = opponents['Avg_Disposals'] / opponents['Avg_Inside50']

metrics = opponents[['Opponent', 'Avg_Inside50', 'Avg_Clearances', 'Offensive_Power', 'Ball_Control']].copy()
metrics.columns = ['Opponent', 'Inside50', 'Clearances', 'Offensive Power', 'Ball Control']
print(metrics.to_string(index=False))

# ============================================================================
# VISUALIZATIONS
# ============================================================================
print("\nGenerating visualizations...")

fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Opposition Analysis Dashboard - 2026 Season', fontsize=16, fontweight='bold')

# Chart 1: Threat Score Ranking
ax1 = axes[0, 0]
threat_ranked = opponents.sort_values('Threat_Score', ascending=True)
colors_threat = ['red' if x > 72 else 'orange' if x > 65 else 'yellow' if x > 58 else 'green' 
                 for x in threat_ranked['Threat_Score']]
bars1 = ax1.barh(range(len(threat_ranked)), threat_ranked['Threat_Score'], color=colors_threat, alpha=0.7)
ax1.set_yticks(range(len(threat_ranked)))
ax1.set_yticklabels(threat_ranked['Opponent'], fontsize=9)
ax1.set_xlabel('Threat Score', fontsize=11, fontweight='bold')
ax1.set_title('Opposition Threat Assessment', fontweight='bold')
ax1.axvline(x=65, color='red', linestyle='--', linewidth=1, alpha=0.5, label='High Threat')
ax1.grid(True, alpha=0.3, axis='x')
ax1.legend()

# Chart 2: Clearances vs Inside 50
ax2 = axes[0, 1]
scatter = ax2.scatter(opponents['Avg_Clearances'], opponents['Avg_Inside50'], 
                      s=200, alpha=0.6, c=opponents['Threat_Score'], cmap='RdYlGn_r')
for idx, row in opponents.iterrows():
    ax2.annotate(row['Opponent'][:8], (row['Avg_Clearances'], row['Avg_Inside50']), 
                fontsize=7, ha='center')
ax2.set_xlabel('Average Clearances', fontsize=11, fontweight='bold')
ax2.set_ylabel('Average Inside 50s', fontsize=11, fontweight='bold')
ax2.set_title('Clearance vs Forward Entry Efficiency', fontweight='bold')
plt.colorbar(scatter, ax=ax2, label='Threat Score')
ax2.grid(True, alpha=0.3)

# Chart 3: Offensive Power by Opponent
ax3 = axes[1, 0]
power_ranked = opponents.sort_values('Offensive_Power', ascending=False)
colors_power = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(power_ranked)))
bars3 = ax3.bar(range(len(power_ranked)), power_ranked['Offensive_Power'], color=colors_power, alpha=0.7)
ax3.set_xticks(range(len(power_ranked)))
ax3.set_xticklabels(power_ranked['Opponent'], rotation=45, ha='right', fontsize=9)
ax3.set_ylabel('Inside50 / Clearances Ratio', fontsize=11, fontweight='bold')
ax3.set_title('Offensive Efficiency (Inside 50 Conversion)', fontweight='bold')
ax3.grid(True, alpha=0.3, axis='y')
ax3.axhline(y=1.1, color='red', linestyle='--', linewidth=1, alpha=0.5)

# Chart 4: Strengths/Weaknesses Network
ax4 = axes[1, 1]
strength_count = opponents['Strength'].value_counts().sort_values(ascending=False)
ax4.barh(range(len(strength_count)), strength_count.values, color='steelblue', alpha=0.7)
ax4.set_yticks(range(len(strength_count)))
ax4.set_yticklabels(strength_count.index, fontsize=10)
ax4.set_xlabel('Number of Teams', fontsize=11, fontweight='bold')
ax4.set_title('Most Common Opponent Strengths', fontweight='bold')
ax4.grid(True, alpha=0.3, axis='x')
for i, v in enumerate(strength_count.values):
    ax4.text(v + 0.05, i, str(v), va='center', fontweight='bold')

plt.tight_layout()
plt.savefig('opposition_analysis_dashboard.png', dpi=300, bbox_inches='tight')
print("Saved: opposition_analysis_dashboard.png")

plt.close('all')
print("\nAnalysis complete.")
