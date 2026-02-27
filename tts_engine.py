import boto3
from contextlib import closing
from langdetect import detect
import os

class PollyTTS:
    def __init__(self, region='ap-south-1'):
        self.client = boto3.client('polly', region_name=region)

        self.voice_map = {
            'hi': ('Aditi', 'neural'),
            'en': ('Raveena', 'neural'),
            'te': ('Kajal', 'standard'),
        }

    def detect_language(self, text):
        try:
            lang = detect(text)
            return lang
        except:
            return "hi"  # fallback

    def synthesize_speech(self, text, output_folder="audio_cache"):
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        language = self.detect_language(text)
        voice_id, engine = self.voice_map.get(language, ('Aditi', 'standard'))

        output_file = os.path.join(output_folder, "response.mp3")

        try:
            response = self.client.synthesize_speech(
                Engine=engine,
                VoiceId=voice_id,
                OutputFormat='mp3',
                Text=text
            )

            if "AudioStream" in response:
                with closing(response["AudioStream"]) as stream:
                    with open(output_file, "wb") as f:
                        f.write(stream.read())

                return output_file

        except Exception as e:
            print(f"TTS failed: {e}")
            return None
