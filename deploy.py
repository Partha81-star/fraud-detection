#!/usr/bin/env python3
"""
Flask Deployment Helper
Simple deployment options for Fraud Detection System
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    print("\n" + "="*60)
    print("  🚀 Fraud Detection System - Flask Deployment")
    print("="*60 + "\n")
    
    print("Choose your deployment option:\n")
    print("1. Run Flask (Development Server)")
    print("2. Run Gunicorn (Production Server)")
    print("0. Exit\n")
    
    choice = input("Enter your choice (0-2): ").strip()
    
    if choice == "1":
        run_flask_dev()
    elif choice == "2":
        run_gunicorn()
    elif choice == "0":
        print("\nGoodbye! 👋\n")
    else:
        print("Invalid choice.")
        main()

def run_flask_dev():
    """Run Flask development server"""
    print("\n" + "="*60)
    print("  🏠 Flask Development Server")
    print("="*60 + "\n")
    
    print("Starting Flask app...\n")
    print("👉 Access at: http://localhost:5000\n")
    print("Press Ctrl+C to stop\n")
    
    try:
        subprocess.run([sys.executable, "app.py"], cwd=Path(__file__).parent)
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
    except Exception as e:
        print(f"❌ Error: {e}")

def run_gunicorn():
    """Run Gunicorn production server"""
    print("\n" + "="*60)
    print("  ⚙️  Gunicorn Production Server")
    print("="*60 + "\n")
    
    # Check if gunicorn is installed
    try:
        import gunicorn
    except ImportError:
        print("Installing Gunicorn...\n")
        subprocess.run([sys.executable, "-m", "pip", "install", "gunicorn"], check=True)
    
    print("Starting Gunicorn server...\n")
    print("👉 Access at: http://localhost:5000\n")
    print("Press Ctrl+C to stop\n")
    
    try:
        subprocess.run(
            ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "120", "wsgi:app"],
            cwd=Path(__file__).parent
        )
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nDeployment cancelled.")
        sys.exit(0)
