📢 JanVaani AI (ಜನವಾಣಿ AI)
Smart Government Scheme Guide & Voice Assistant

JanVaani AI is a Python-based intelligent assistant designed to bridge the gap between citizens and government schemes in Karnataka. By leveraging web scraping and voice synthesis, it provides a user-friendly way to discover benefits in the local language (Kannada).

✨ Features
Real-time Scraping: Fetches the latest government scheme data via Schema_Scrapper.py.

Voice-First Interface: Integrated TTS (Text-to-Speech) engine for accessibility.

Smart Caching: Uses janvaani_cache.json to ensure fast responses and offline availability of previously fetched data.

User-Friendly GUI: A clean, dark-themed dashboard built for ease of use.

🛠️ Tech Stack
Language: Python 3.x

GUI Framework: Tkinter / CustomTkinter

Automation: Selenium/BeautifulSoup (Web Scraping)

Audio: gTTS / pyttsx3 & custom Audio Player

Data: JSON-based local caching

📂 Project Structure
Gui_app.py: The main entry point for the application.

JanVaaniassistant.py: Core logic and AI integration.

tts_engine.py: Handles Kannada speech synthesis.

Schema_Scrapper.py: Logic for extracting data from government portals.

audio_cache/: Stores generated voice files for performance optimization.

🚀 Getting Started
Clone the repository:

Bash
git clone https://github.com/yourusername/JanVaani-AI.git
Setup Virtual Environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install Dependencies:

Bash
pip install -r requirements.txt
Run the App:

Bash
python Gui_app.py
🚧 Current Status
This project is currently in active development.

[x] Basic GUI Layout

[x] Scheme Scraper Logic

[ ] Multi-module Backend Initialization (In Progress)

[ ] Full Voice Recognition Integration
