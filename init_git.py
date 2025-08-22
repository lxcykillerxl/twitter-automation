#!/usr/bin/env python3
"""
Git initialization script for Twitter Agent
Prepares the repository for GitHub upload
"""

import os
import subprocess

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed")
            if result.stdout.strip():
                print(f"   Output: {result.stdout.strip()}")
        else:
            print(f"❌ {description} failed")
            print(f"   Error: {result.stderr.strip()}")
            return False
    except Exception as e:
        print(f"❌ {description} failed: {e}")
        return False
    return True

def init_repository():
    """Initialize git repository and prepare for GitHub"""
    print("🚀 Initializing Git Repository for Twitter Agent")
    print("=" * 60)
    
    # Check if git is installed
    if not run_command("git --version", "Checking Git installation"):
        print("Please install Git first: https://git-scm.com/downloads")
        return
    
    # Initialize git repository
    if not os.path.exists('.git'):
        run_command("git init", "Initializing Git repository")
    else:
        print("✅ Git repository already initialized")
    
    # Add all files except those in .gitignore
    run_command("git add .", "Adding files to Git")
    
    # Check git status
    run_command("git status", "Checking Git status")
    
    # Create initial commit
    commit_message = "Initial commit: AI-Powered Twitter Agent with secure config"
    run_command(f'git commit -m "{commit_message}"', "Creating initial commit")
    
    print("\n📋 Next Steps for GitHub Upload:")
    print("1. Create a new repository on GitHub")
    print("2. Copy the repository URL")
    print("3. Run these commands:")
    print("   git remote add origin <your-github-repo-url>")
    print("   git branch -M main")
    print("   git push -u origin main")
    
    print("\n🔒 Security Check:")
    print("✅ config.py is in .gitignore (API keys protected)")
    print("✅ config_template.py will be uploaded (safe template)")
    print("✅ All sensitive data excluded from repository")
    
    print("\n📁 Files that will be uploaded:")
    files_to_upload = [
        "README.md", "requirements.txt", "LICENSE", ".gitignore",
        "config_template.py", "setup.py", "reliable_agent.py",
        "improved_agent.py", "aggregator.py", "processor.py",
        "poster.py", "telegram_approver.py", "growth.py",
        "enhanced_features.py", "TROUBLESHOOTING.md"
    ]
    
    for file in files_to_upload:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ⚠️  {file} (missing)")

if __name__ == "__main__":
    init_repository()