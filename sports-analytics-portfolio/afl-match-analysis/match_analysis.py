"""
AFL Match Performance Analysis
Analyzes key statistics that influence match outcomes
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

# Load dataset
data = pd.read_csv("sample_match_data.csv")

print("=" * 60)
print("AFL MATCH PERFORMANCE ANALYSIS")
print("=" * 60)
print(f"\nDataset: {len(data)} matches analyzed")
print(f"Teams: {data['Team'].nunique()} teams")
print(f"Seasons: {data['Year'].nunique()} seasons\n")

# ============================================================================
# 1. WIN/LOSS ANALYSIS
# ============================================================================
print("\n1. WIN/LOSS ANALYSIS")
print("-" * 60)
wins = data['Win'].sum()
losses = len(data) - wins
win_percentage = (wins / len(data)) * 100
print(f"Total Wins: {wins}")
print(f"Total Losses: {losses}")
print(f"Overall Win Rate: {win_percentage:.1f}%")

# ============================================================================
# 2. STAT COMPARISON: WINS VS LOSSES
# ============================================================================
print("\n2. AVERAGE STATS: WINS vs LOSSES")
print("-" * 60)
stats_comparison = data.groupby('Win')[['Clearances', 'Inside50', 'DisposalsTotal', 
                                         'MarksInside50', 'Tackles', 'ContestPossessions']].mean()
stats_comparison.index = ['Losses (0)', 'Wins (1)']
print(stats_comparison.round(2))

# Calculate differences
print("\nStat Differences (Win avg - Loss avg):")
for col in ['Clearances', 'Inside50', 'DisposalsTotal', 'MarksInside50', 'Tackles', 'ContestPossessions']:
    win_avg = data[data['Win'] == 1][col].mean()
    loss_avg = data[data['Win'] == 0][col].mean()
    diff = win_avg - loss_avg
    pct_diff = (diff / loss_avg) * 100
    print(f"  {col:20} +{diff:5.1f} ({pct_diff:+.1f}%)")

# ============================================================================
# 3. CORRELATION ANALYSIS
# ============================================================================
print("\n3. CORRELATION WITH WIN/LOSS")
print("-" * 60)
correlation_cols = ['Clearances', 'Inside50', 'DisposalsTotal', 'MarksInside50', 
                    'Tackles', 'ContestPossessions']
correlations = data[correlation_cols + ['Win']].corr()['Win'].drop('Win').sort_values(ascending=False)
print(correlations.round(3))

# ============================================================================
# 4. STATISTICAL SIGNIFICANCE (T-TESTS)
# ============================================================================
print("\n4. STATISTICAL SIGNIFICANCE (T-TESTS)")
print("-" * 60)
for col in correlation_cols:
    wins_data = data[data['Win'] == 1][col]
    losses_data = data[data['Win'] == 0][col]
    t_stat, p_value = stats.ttest_ind(wins_data, losses_data)
    significance = "***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"
    print(f"  {col:20} p-value: {p_value:.4f} {significance}")

# ============================================================================
# 5. KEY INSIGHTS
# ============================================================================
print("\n5. KEY INSIGHTS")
print("-" * 60)

# Find most important factor
most_important = correlations.idxmax()
most_corr_value = correlations.max()
print(f"✓ Most Important Factor: {most_important} (r = {most_corr_value:.3f})")

# Inside 50 analysis
inside50_wins = data[data['Win'] == 1]['Inside50'].mean()
inside50_losses = data[data['Win'] == 0]['Inside50'].mean()
print(f"✓ Inside 50 Entry Efficiency:")
print(f"    Winning teams average: {inside50_wins:.1f} inside 50s")
print(f"    Losing teams average: {inside50_losses:.1f} inside 50s")
print(f"    Difference: +{inside50_wins - inside50_losses:.1f} (+{((inside50_wins - inside50_losses)/inside50_losses)*100:.1f}%)")

# Clearance analysis
clear_wins = data[data['Win'] == 1]['Clearances'].mean()
clear_losses = data[data['Win'] == 0]['Clearances'].mean()
print(f"\n✓ Clearance Efficiency:")
print(f"    Winning teams average: {clear_wins:.1f} clearances")
print(f"    Losing teams average: {clear_losses:.1f} clearances")

print("\n" + "=" * 60)
print("CONCLUSION")
print("=" * 60)
print("""
Teams with higher Inside 50 entries show a significantly greater 
probability of winning matches. This highlights the importance of:
  • Territory and forward-half pressure
  • Ball movement efficiency  
  • Conversion of possession into scoring opportunities
  
Clearances also show strong correlation with winning outcomes,
indicating that midfield control is critical to match success.
""")
print("=" * 60)

# ============================================================================
# GENERATE VISUALIZATIONS
# ============================================================================
print("\n✓ Generating visualizations...")

# Chart 1: Inside 50 vs Win Percentage
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('AFL Match Performance Analysis - Key Metrics', fontsize=16, fontweight='bold')

# Inside 50 scatter
ax1 = axes[0, 0]
colors = ['red' if x == 0 else 'green' for x in data['Win']]
ax1.scatter(data['Inside50'], data['Win'], alpha=0.6, c=colors, s=100)
z = np.polyfit(data['Inside50'], data['Win'], 1)
p = np.poly1d(z)
ax1.plot(data['Inside50'], p(data['Inside50']), "b--", linewidth=2, label='Trend')
ax1.set_xlabel('Inside 50 Entries', fontsize=11, fontweight='bold')
ax1.set_ylabel('Match Result (0=Loss, 1=Win)', fontsize=11, fontweight='bold')
ax1.set_title(f'Inside 50s vs Match Outcome (r={correlations["Inside50"]:.3f})', fontweight='bold')
ax1.grid(True, alpha=0.3)
ax1.legend()

# Clearances scatter
ax2 = axes[0, 1]
ax2.scatter(data['Clearances'], data['Win'], alpha=0.6, c=colors, s=100)
z = np.polyfit(data['Clearances'], data['Win'], 1)
p = np.poly1d(z)
ax2.plot(data['Clearances'], p(data['Clearances']), "b--", linewidth=2, label='Trend')
ax2.set_xlabel('Clearances', fontsize=11, fontweight='bold')
ax2.set_ylabel('Match Result (0=Loss, 1=Win)', fontsize=11, fontweight='bold')
ax2.set_title(f'Clearances vs Match Outcome (r={correlations["Clearances"]:.3f})', fontweight='bold')
ax2.grid(True, alpha=0.3)
ax2.legend()

# Bar chart: Average stats comparison
ax3 = axes[1, 0]
stats_to_plot = ['Clearances', 'Inside50', 'Tackles', 'ContestPossessions']
x = np.arange(len(stats_to_plot))
width = 0.35
win_means = [data[data['Win'] == 1][col].mean() for col in stats_to_plot]
loss_means = [data[data['Win'] == 0][col].mean() for col in stats_to_plot]
ax3.bar(x - width/2, win_means, width, label='Wins', color='green', alpha=0.7)
ax3.bar(x + width/2, loss_means, width, label='Losses', color='red', alpha=0.7)
ax3.set_ylabel('Average Value', fontsize=11, fontweight='bold')
ax3.set_title('Average Stats: Wins vs Losses', fontweight='bold')
ax3.set_xticks(x)
ax3.set_xticklabels(stats_to_plot, rotation=45, ha='right')
ax3.legend()
ax3.grid(True, alpha=0.3, axis='y')

# Correlation heatmap
ax4 = axes[1, 1]
corr_data = correlations.sort_values(ascending=True)
colors_bar = ['green' if x > 0 else 'red' for x in corr_data.values]
ax4.barh(range(len(corr_data)), corr_data.values, color=colors_bar, alpha=0.7)
ax4.set_yticks(range(len(corr_data)))
ax4.set_yticklabels(corr_data.index)
ax4.set_xlabel('Correlation with Win', fontsize=11, fontweight='bold')
ax4.set_title('Stat Correlation with Match Wins', fontweight='bold')
ax4.axvline(x=0, color='black', linestyle='-', linewidth=0.5)
ax4.grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('charts/match_performance_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Saved: charts/match_performance_analysis.png")

# Chart 2: Win percentage by inside 50 brackets
fig2, ax = plt.subplots(figsize=(12, 6))
data['Inside50_Bracket'] = pd.cut(data['Inside50'], bins=[40, 45, 50, 55, 60], 
                                   labels=['40-45', '45-50', '50-55', '55-60'])
win_by_bracket = data.groupby('Inside50_Bracket', observed=True)['Win'].agg(['sum', 'count'])
win_by_bracket['win_pct'] = (win_by_bracket['sum'] / win_by_bracket['count'] * 100)

ax.bar(range(len(win_by_bracket)), win_by_bracket['win_pct'], color=['red', 'orange', 'lightgreen', 'green'], alpha=0.7)
ax.set_xticks(range(len(win_by_bracket)))
ax.set_xticklabels(win_by_bracket.index)
ax.set_ylabel('Win Percentage (%)', fontsize=12, fontweight='bold')
ax.set_xlabel('Inside 50 Entry Range', fontsize=12, fontweight='bold')
ax.set_title('Win Rate by Inside 50 Entry Brackets', fontsize=14, fontweight='bold')
ax.set_ylim([0, 105])
for i, v in enumerate(win_by_bracket['win_pct']):
    ax.text(i, v + 2, f'{v:.0f}%', ha='center', fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('charts/inside50_win_correlation.png', dpi=300, bbox_inches='tight')
print("✓ Saved: charts/inside50_win_correlation.png")

plt.close('all')
print("\n✓ All visualizations complete!")
