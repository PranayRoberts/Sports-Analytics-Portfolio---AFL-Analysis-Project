#!/bin/bash
# Quick Start Guide - Sports Analytics Portfolio

echo "=================================================="
echo "Sports Analytics Portfolio - Quick Start"
echo "=================================================="
echo ""

# Step 1: Check Python
echo "Step 1: Checking Python installation..."
python --version
if [ $? -eq 0 ]; then
    echo "✅ Python is installed"
else
    echo "❌ Python is not installed. Please install Python 3.8+"
    exit 1
fi

echo ""
echo "Step 2: Installing dependencies..."
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "Step 3: Running all projects..."
python run_all_projects.py
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ All projects completed successfully!"
    echo ""
    echo "Generated outputs:"
    echo "  📊 afl-match-analysis/charts/"
    echo "  📊 player-performance-dashboard/"
    echo "  📊 opposition-analysis-report/"
    echo ""
else
    echo "❌ Some projects failed. Check error messages above."
    exit 1
fi

echo "=================================================="
echo "Setup complete! Check README.md for next steps."
echo "=================================================="
