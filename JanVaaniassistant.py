import speech_recognition as sr
import sounddevice as sd
import pyaudio
import boto3
import os


class KannadaGovtAssistant:

    def __init__(self):
        self.recognizer = sr.Recognizer()

        # AWS Polly client
        self.client = boto3.client(
            "polly",
            region_name="ap-south-1"
        )

        # Voice mapping for multilingual support
        self.voice_map = {
            "kn-IN": "Aditi",
            "hi-IN": "Aditi",
            "en-IN": "Matthew"
        }

    # ----------------------------------------------------
    # SPEECH TO TEXT
    # ----------------------------------------------------
    def listen_and_transcribe(self, duration=5, language="kn-IN"):
        print("Listening...")
        fs = 16000

        recording = sd.rec(
            int(duration * fs),
            samplerate=fs,
            channels=1,
            dtype="int16"
        )
        sd.wait()

        audio_data = sr.AudioData(recording.tobytes(), fs, 2)

        try:
            text = self.recognizer.recognize_google(
                audio_data,
                language=language
            )
            print("User said:", text)
            return text

        except sr.UnknownValueError:
            return None

    # ----------------------------------------------------
    # STREAMING TEXT TO SPEECH (LOW LATENCY)
    # ----------------------------------------------------
    def stream_tts_response(self, text, language="kn-IN"):

        try:
            response = self.client.synthesize_speech(
                Engine="neural",
                LanguageCode=language,
                VoiceId=self.voice_map.get(language, "Aditi"),
                OutputFormat="pcm",
                Text=text
            )

            p = pyaudio.PyAudio()

            stream = p.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=16000,
                output=True
            )

            if "AudioStream" in response:
                while True:
                    chunk = response["AudioStream"].read(1024)
                    if not chunk:
                        break
                    stream.write(chunk)

            stream.stop_stream()
            stream.close()
            p.terminate()

        except Exception as e:
            print("Streaming failed:", e)
