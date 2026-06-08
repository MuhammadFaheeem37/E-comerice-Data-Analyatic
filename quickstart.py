#!/usr/bin/env python3
"""
Quick Start Script for Data Analytics Dashboard
This script helps you get the project running in a few simple steps
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n[*] {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"[✓] {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[✗] Error during {description}: {e}")
        if e.stderr:
            print(f"Error details: {e.stderr}")
        return False

def main():
    print("""
    ╔════════════════════════════════════════════╗
    ║   Data Analytics Dashboard - Quick Start   ║
    ╚════════════════════════════════════════════╝
    """)
    
    project_dir = Path(__file__).parent
    os.chdir(project_dir)
    
    # Step 1: Install dependencies
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt", 
                       "Installing dependencies"):
        return False
    
    # Step 2: Run data analysis
    if not run_command(f"{sys.executable} data_analysis.py", 
                       "Running data analysis"):
        return False
    
    # Step 3: Start Flask server
    print(f"\n[✓] Setup completed successfully!")
    print(f"\n[*] Starting Flask server...")
    print(f"    Dashboard will be available at: http://localhost:5000")
    print(f"    Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run(f"{sys.executable} app.py", shell=True)
    except KeyboardInterrupt:
        print("\n[*] Server stopped by user")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
