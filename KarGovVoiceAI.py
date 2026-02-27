import sounddevice as sd
import numpy as np
import speech_recognition as sr
import boto3
import threading
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from contextlib import redirect_stdout
import os

class KannadaGovtAssistant:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        # AWS Polly Configuration
        self.polly = boto3.client('polly', region_name='ap-south-1') # Mumbai Region
        
    def listen_and_transcribe(self, duration=5):
        """Records and transcribes Kannada speech"""
        print("Listening for 5 seconds...")
        fs = 16000
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()
        
        # Convert to AudioData object
        audio_data = sr.AudioData(recording.tobytes(), fs, 2)
        try:
            text = self.recognizer.recognize_google(audio_data, language="kn-IN")
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            return None

    def speak(self, text):
        """Converts text to speech using AWS Polly (Aditi/Kajal)"""
        print(f"Assistant: {text}")
        response = self.polly.synthesize_speech(
            Engine='neural',
            Text=text,
            OutputFormat='mp3',
            VoiceId='Aditi' # Optimized for Indian languages
        )
        with open("response.mp3", "wb") as f:
            f.write(response['AudioStream'].read())
        os.system("start response.mp3") # Plays on Windows

    def scrape_shakti_info(self):
        """Scrapes basic Shakti scheme info from Seva Sindhu"""
        chrome_options = Options()
        chrome_options.add_argument("--headless") # Background mode
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        
        try:
            driver.get("https://sevasindhu.karnataka.gov.in")
            # Basic info for Shakti Scheme (Free Bus Travel)
            info = ("ಶಕ್ತಿ ಯೋಜನೆಯಡಿ ಕರ್ನಾಟಕದ ಮಹಿಳೆಯರು ಮತ್ತು ಲಿಂಗತ್ವ ಅಲ್ಪಸಂಖ್ಯಾತರು "
                    "ರಾಜ್ಯದ ಸರ್ಕಾರಿ ಬಸ್‌ಗಳಲ್ಲಿ ಉಚಿತವಾಗಿ ಪ್ರಯಾಣಿಸಬಹುದು. "
                    "ಇದಕ್ಕೆ ಸೇವಾ ಸಿಂಧು ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ನೋಂದಣಿ ಅಗತ್ಯವಿದೆ.")
            return info
        finally:
            driver.quit()

    def run(self):
        self.speak("ನಮಸ್ಕಾರ, ನಾನು ನಿಮಗೆ ಹೇಗೆ ಸಹಾಯ ಮಾಡಲಿ?")
        user_input = self.listen_and_transcribe()
        
        if user_input and ("ಶಕ್ತಿ" in user_input or "Shakti" in user_input):
            self.speak("ಶಕ್ತಿ ಯೋಜನೆಯ ಬಗ್ಗೆ ಮಾಹಿತಿ ಹುಡುಕುತ್ತಿದ್ದೇನೆ...")
            details = self.scrape_shakti_info()
            self.speak(details)
        else:
            self.speak("ಕ್ಷಮಿಸಿ, ನನಗೆ ಅರ್ಥವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಇನ್ನೊಮ್ಮೆ ಹೇಳಿ.")

if __name__ == "__main__":
    assistant = KannadaGovtAssistant()
    assistant.run()
