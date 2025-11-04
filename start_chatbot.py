"""
Simple startup script for the personal growth chatbot
"""
import subprocess
import sys
import os

def main():
    print("🌱 Personal Growth & Development Chatbot")
    print("=" * 40)
    print("Starting the chatbot application...\n")
    
    # Check if required files exist
    if not os.path.exists("data/personal_growth_content.txt"):
        print("❌ Error: Knowledge base file not found!")
        print("   Please make sure 'data/personal_growth_content.txt' exists.")
        return
    
    print("✅ All files are present.")
    print("ℹ️  Note: On first run, the chatbot will download embedding models (100-200MB).")
    print("   This may take a few minutes depending on your internet connection.\n")
    
    # Try to run the chatbot
    try:
        print("🚀 Launching chatbot interface...")
        print("   Your browser will open automatically.")
        print("   Press Ctrl+C in this window to stop the chatbot.\n")
        
        # Run the streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "chatbot.py"], check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running chatbot: {e}")
        print("\nTry installing dependencies first:")
        print("   pip install -r requirements_simple.txt")
        
    except KeyboardInterrupt:
        print("\n👋 Chatbot stopped. Goodbye!")

if __name__ == "__main__":
    main()