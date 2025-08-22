#!/usr/bin/env python3
"""
Setup script for Twitter Agent
Helps users configure the bot quickly
"""

import os
import shutil

def setup_config():
    """Copy config template and guide user through setup"""
    print("🤖 Twitter Agent Setup")
    print("=" * 50)
    
    # Check if config.py already exists
    if os.path.exists('config.py'):
        print("⚠️  config.py already exists!")
        response = input("Do you want to overwrite it? (y/N): ")
        if response.lower() != 'y':
            print("Setup cancelled.")
            return
    
    # Copy template
    try:
        shutil.copy('config_template.py', 'config.py')
        print("✅ Created config.py from template")
    except FileNotFoundError:
        print("❌ config_template.py not found!")
        return
    
    print("\n📝 Next Steps:")
    print("1. Edit config.py and add your API credentials")
    print("2. Get API keys from:")
    print("   • Twitter: https://developer.twitter.com/en/portal/dashboard")
    print("   • Reddit: https://www.reddit.com/prefs/apps")
    print("   • Telegram: Message @BotFather")
    print("   • Gemini: https://makersuite.google.com/app/apikey")
    print("3. Run: python reliable_agent.py")
    
    print("\n🔧 Test your setup with:")
    print("   python test_memes.py")
    print("   python test_poster.py")

def install_dependencies():
    """Install required packages"""
    print("\n📦 Installing dependencies...")
    os.system("pip install -r requirements.txt")
    print("✅ Dependencies installed")

if __name__ == "__main__":
    setup_config()
    
    install_deps = input("\nInstall dependencies now? (Y/n): ")
    if install_deps.lower() != 'n':
        install_dependencies()
    
    print("\n🚀 Setup complete! Edit config.py and run the agent.")