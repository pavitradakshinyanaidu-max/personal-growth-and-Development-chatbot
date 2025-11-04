@echo off
echo Installing required packages...
pip install -r requirements.txt

echo Starting Personal Growth Chatbot...
python -m streamlit run chatbot.py

pause