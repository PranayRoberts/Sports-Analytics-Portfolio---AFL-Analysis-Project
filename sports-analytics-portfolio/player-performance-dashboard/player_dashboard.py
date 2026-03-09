"""
AFL Player Performance Dashboard
Analyzes individual player metrics and creates performance profiles
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load player data
players = pd.read_csv("player_stats.csv")

print("=" * 70)
print("AFL PLAYER PERFORMANCE DASHBOARD")
print("=" * 70)
print(f"\nTotal Players Analyzed: {len(players)}")
print(f"Teams: {players['Team'].nunique()}")
print(f"Games Analyzed: {players['Games'].iloc[0]}\n")

# ============================================================================
# 1. TOP PERFORMERS OVERALL
# ============================================================================
print("1. TOP 10 PLAYERS BY AVERAGE RATING")
print("-" * 70)
top_players = players.nlargest(10, 'TopAverageRating')[['Player', 'Team', 'TopAverageRating', 'Disposals', 'Efficiency']]
for idx, row in top_players.iterrows():
    print(f"  {row['Player']:20} ({row['Team']:12}) - Rating: {row['TopAverageRating']:6.1f} | Disp: {row['Disposals']:.0f} | Eff: {row['Efficiency']:.1f}%")

# ============================================================================
# 2. POSITION-BASED ANALYSIS
# ============================================================================
print("\n2. PLAYER ROLE CLASSIFICATION")
print("-" * 70)

def classify_player_role(row):
    """Classify players by their statistical profile"""
    if row['HitOuts'] > 50:
        return "Ruckman"
    elif row['Marks'] > 35 and row['Disposals'] < 80:
        return "Key Forward"
    elif row['Disposals'] > 120 and row['Tackles'] > 40:
        return "Midfielder"
    elif row['Tackles'] > 45 and row['Marks'] < 25:
        return "Interceptor/Defender"
    else:
        return "Versatile Player"

players['Role'] = players.apply(classify_player_role, axis=1)

role_stats = players.groupby('Role').agg({
    'Disposals': 'mean',
    'Tackles': 'mean',
    'Marks': 'mean',
    'GoalAssists': 'mean',
    'TopAverageRating': 'mean',
    'Player': 'count'
}).round(1)
role_stats.columns = ['Avg Disposals', 'Avg Tackles', 'Avg Marks', 'Avg Assists', 'Avg Rating', 'Count']
print(role_stats)

# ============================================================================
# 3. EFFICIENCY LEADERS
# ============================================================================
print("\n3. EFFICIENCY LEADERS (Top 8)")
print("-" * 70)
efficiency_leaders = players.nlargest(8, 'Efficiency')[['Player', 'Team', 'Efficiency', 'Disposals', 'GoalAssists']]
for idx, row in efficiency_leaders.iterrows():
    print(f"  {row['Player']:20} - {row['Efficiency']:.1f}% efficiency | {row['Disposals']:.0f} disp | {row['GoalAssists']:.0f} assists")

# ============================================================================
# 4. GOAL CONTRIBUTION LEADERS
# ============================================================================
print("\n4. GOAL CONTRIBUTION LEADERS (Assists)")
print("-" * 70)
goal_leaders = players.nlargest(8, 'GoalAssists')[['Player', 'Team', 'GoalAssists', 'Marks', 'Disposals']]
for idx, row in goal_leaders.iterrows():
    print(f"  {row['Player']:20} - {row['GoalAssists']:.0f} assists | {row['Marks']:.0f} marks | {row['Disposals']:.0f} disp")

# ============================================================================
# 5. TEAM PERFORMANCE ANALYSIS
# ============================================================================
print("\n5. TEAM AVERAGE STATS")
print("-" * 70)
team_stats = players.groupby('Team').agg({
    'Disposals': 'mean',
    'Tackles': 'mean',
    'Marks': 'mean',
    'GoalAssists': 'mean',
    'Efficiency': 'mean',
    'TopAverageRating': 'mean',
    'Player': 'count'
}).round(1)
team_stats.columns = ['Avg Disp', 'Avg Tack', 'Avg Marks', 'Avg Assist', 'Avg Eff%', 'Avg Rating', 'Players']
print(team_stats.sort_values('Avg Rating', ascending=False))

# ============================================================================
# 6. STAT CORRELATIONS
# ============================================================================
print("\n6. KEY STAT CORRELATIONS")
print("-" * 70)
print("Correlation with Average Rating:")
stat_cols = ['Disposals', 'Tackles', 'Marks', 'GoalAssists', 'Efficiency', 'OnePercenters']
correlations = players[stat_cols + ['TopAverageRating']].corr()['TopAverageRating'].drop('TopAverageRating').sort_values(ascending=False)
for stat, corr in correlations.items():
    impact = "***" if abs(corr) > 0.7 else "**" if abs(corr) > 0.5 else "*" if abs(corr) > 0.3 else ""
    print(f"  {stat:20} {corr:+.3f} {impact}")

# ============================================================================
# 7. PLAYER BENCHMARKS
# ============================================================================
print("\n7. POSITION-SPECIFIC BENCHMARKS")
print("-" * 70)
for role in players['Role'].unique():
    role_players = players[players['Role'] == role]
    avg_rating = role_players['TopAverageRating'].mean()
    print(f"\n{role}:")
    print(f"  Average Rating: {avg_rating:.1f}")
    print(f"  Avg Disposals: {role_players['Disposals'].mean():.0f}")
    print(f"  Avg Marks: {role_players['Marks'].mean():.0f}")
    print(f"  Avg Tackles: {role_players['Tackles'].mean():.0f}")
    print(f"  Best Performer: {role_players.nlargest(1, 'TopAverageRating')['Player'].values[0]}")

# ============================================================================
# VISUALIZATIONS
# ============================================================================
print("\n" + "=" * 70)
print("GENERATING VISUALIZATIONS...")
print("=" * 70)

# Chart 1: Top 12 Players
fig, ax = plt.subplots(figsize=(14, 8))
top12 = players.nlargest(12, 'TopAverageRating')
colors = ['#1f77b4' if team == 'Collingwood' else '#ff7f0e' if team == 'Carlton' else '#2ca02c' 
          if team == 'Brisbane Lions' else '#d62728' if team == 'Richmond' else '#9467bd' 
          for team in top12['Team']]
bars = ax.barh(range(len(top12)), top12['TopAverageRating'], color=colors, alpha=0.8)
ax.set_yticks(range(len(top12)))
ax.set_yticklabels([f"{row['Player']} ({row['Team']})" for _, row in top12.iterrows()], fontsize=10)
ax.set_xlabel('Average Rating', fontsize=12, fontweight='bold')
ax.set_title('Top 12 AFL Players by Average Rating (2026)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
for i, (idx, row) in enumerate(top12.iterrows()):
    ax.text(row['TopAverageRating'] + 0.5, i, f"{row['TopAverageRating']:.1f}", 
            va='center', fontweight='bold')
ax.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('collingwood_top_players.png', dpi=300, bbox_inches='tight')
print("✓ Saved: collingwood_top_players.png")

# Chart 2: Player Role Distribution
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('AFL Player Performance Dashboard', fontsize=16, fontweight='bold')

# Role distribution pie chart
ax1 = axes[0, 0]
role_counts = players['Role'].value_counts()
colors_pie = plt.cm.Set3(np.linspace(0, 1, len(role_counts)))
ax1.pie(role_counts, labels=role_counts.index, autopct='%1.1f%%', colors=colors_pie, startangle=90)
ax1.set_title('Player Role Distribution', fontweight='bold')

# Disposals vs Rating scatter
ax2 = axes[0, 1]
colors_scatter = ['red' if role == 'Midfielder' else 'blue' if role == 'Key Forward' 
                  else 'green' if role == 'Defender' else 'orange' 
                  for role in players['Role']]
scatter = ax2.scatter(players['Disposals'], players['TopAverageRating'], 
                      s=100, alpha=0.6, c=players['Efficiency'], cmap='RdYlGn')
ax2.set_xlabel('Disposals per Game', fontsize=11, fontweight='bold')
ax2.set_ylabel('Average Rating', fontsize=11, fontweight='bold')
ax2.set_title('Disposals vs Performance Rating', fontweight='bold')
plt.colorbar(scatter, ax=ax2, label='Efficiency %')
ax2.grid(True, alpha=0.3)

# Goals assists by position
ax3 = axes[1, 0]
assists_by_role = players.groupby('Role')['GoalAssists'].mean().sort_values(ascending=False)
ax3.bar(range(len(assists_by_role)), assists_by_role.values, 
        color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'], alpha=0.7)
ax3.set_xticks(range(len(assists_by_role)))
ax3.set_xticklabels(assists_by_role.index, rotation=45, ha='right')
ax3.set_ylabel('Average Goal Assists', fontsize=11, fontweight='bold')
ax3.set_title('Goal Contribution by Player Role', fontweight='bold')
ax3.grid(True, alpha=0.3, axis='y')

# Efficiency distribution
ax4 = axes[1, 1]
ax4.hist(players['Efficiency'], bins=15, color='steelblue', alpha=0.7, edgecolor='black')
ax4.axvline(players['Efficiency'].mean(), color='red', linestyle='--', linewidth=2, label=f'Average: {players["Efficiency"].mean():.1f}%')
ax4.set_xlabel('Efficiency (%)', fontsize=11, fontweight='bold')
ax4.set_ylabel('Number of Players', fontsize=11, fontweight='bold')
ax4.set_title('Possession Efficiency Distribution', fontweight='bold')
ax4.legend()
ax4.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('player_performance_dashboard.png', dpi=300, bbox_inches='tight')
print("✓ Saved: player_performance_dashboard.png")

# Chart 3: Team comparison
fig, ax = plt.subplots(figsize=(12, 6))
team_ratings = players.groupby('Team')['TopAverageRating'].mean().sort_values(ascending=False)
colors_team = plt.cm.Set3(np.linspace(0, 1, len(team_ratings)))
bars = ax.bar(range(len(team_ratings)), team_ratings.values, color=colors_team, alpha=0.8)
ax.set_xticks(range(len(team_ratings)))
ax.set_xticklabels(team_ratings.index, rotation=45, ha='right')
ax.set_ylabel('Average Player Rating', fontsize=12, fontweight='bold')
ax.set_title('Team Average Performance Rating', fontsize=14, fontweight='bold')
for i, v in enumerate(team_ratings.values):
    ax.text(i, v + 0.5, f'{v:.1f}', ha='center', fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('team_performance_comparison.png', dpi=300, bbox_inches='tight')
print("✓ Saved: team_performance_comparison.png")

plt.close('all')
print("\n" + "=" * 70)
print("Dashboard complete! Check the PNG files for visualizations.")
print("=" * 70)
