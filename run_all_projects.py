"""
Master Script - Run All Sports Analytics Projects
Executes all three projects and generates complete portfolio output
"""

import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

def print_header(title):
    """Print formatted header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")

def run_project(project_name, script_path):
    """Run a single project and handle errors"""
    print_header(f"RUNNING: {project_name}")
    
    try:
        # Change to project directory
        project_dir = os.path.dirname(script_path)
        original_dir = os.getcwd()
        os.chdir(project_dir)
        
        # Run the script
        result = subprocess.run([sys.executable, os.path.basename(script_path)], 
                              capture_output=False, text=True)
        
        os.chdir(original_dir)
        
        if result.returncode == 0:
            print(f"\n✅ {project_name} completed successfully!")
            return True
        else:
            print(f"\n❌ {project_name} encountered an error.")
            return False
            
    except Exception as e:
        print(f"\n❌ Error running {project_name}: {str(e)}")
        os.chdir(original_dir)
        return False

def main():
    """Main execution function"""
    print_header("SPORTS ANALYTICS PORTFOLIO - MASTER RUNNER")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # Define projects
    projects = [
        ("Project 1: AFL Match Performance Analysis", 
         "afl-match-analysis/match_analysis.py"),
        ("Project 2: Player Performance Dashboard", 
         "player-performance-dashboard/player_dashboard.py"),
        ("Project 3: Opposition Analysis Report", 
         "opposition-analysis-report/match_preview_generator.py"),
    ]
    
    # Run each project
    results = {}
    for project_name, script_path in projects:
        results[project_name] = run_project(project_name, script_path)
    
    # Summary
    print_header("PORTFOLIO EXECUTION SUMMARY")
    
    successful = sum(1 for v in results.values() if v)
    total = len(results)
    
    for project_name, success in results.items():
        status = "✅ SUCCESS" if success else "❌ FAILED"
        print(f"{status} - {project_name}")
    
    print(f"\nCompletion Rate: {successful}/{total} projects")
    print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Output locations
    print("\n" + "=" * 80)
    print("OUTPUT FILES GENERATED:")
    print("=" * 80)
    print("""
    Project 1 Outputs:
      📊 afl-match-analysis/charts/match_performance_analysis.png
      📊 afl-match-analysis/charts/inside50_win_correlation.png
      📄 afl-match-analysis/insights.md
    
    Project 2 Outputs:
      📊 player-performance-dashboard/player_performance_dashboard.png
      📊 player-performance-dashboard/collingwood_top_players.png
      📊 player-performance-dashboard/team_performance_comparison.png
      📄 player-performance-dashboard/README.md
    
    Project 3 Outputs:
      📊 opposition-analysis-report/opposition_analysis_dashboard.png
      📄 opposition-analysis-report/README.md
    
    All visualizations are high-resolution (300 DPI) for presentations.
    """)
    
    print("=" * 80)
    print("✨ Portfolio generation complete!")
    print("=" * 80)
    
    return 0 if successful == total else 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
