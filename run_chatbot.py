import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def run_chatbot():
    """Run the Streamlit chatbot application"""
    print("Starting the Personal Growth Chatbot...")
    # Use subprocess to run streamlit to avoid import issues
    subprocess.run([sys.executable, "-m", "streamlit", "run", "chatbot.py"])

if __name__ == "__main__":
    # Install requirements if missing
    try:
        subprocess.run([sys.executable, "-c", "import streamlit"], 
                      check=True, capture_output=True)
    except subprocess.CalledProcessError:
        print("Installing required packages...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    run_chatbot()