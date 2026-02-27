import customtkinter as ctk
import threading
import traceback
from audio_player import play_audio

# ===============================
# SAFE IMPORTS
# ===============================
try:
    from JanVaaniassistant import KannadaGovtAssistant
    from Schema_Scrapper import SchemeScraper
    from tts_engine import PollyTTS
    from Schema_Cache import SchemeCache
except ImportError as e:
    print("❌ Import Error:", e)
    raise


# ===============================
# MAIN GUI CLASS
# ===============================
class JanVaaniGUI:

    # ==========================================
    # INITIALIZATION
    # ==========================================
    def __init__(self):

        # ---------- Window Setup ----------
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.window = ctk.CTk()
        self.window.title("JanVaani AI - Smart Government Scheme Guide")
        self.window.geometry("820x700")
        self.window.resizable(False, False)

        # ---------- Backend Modules ----------
        self.stt = None
        self.scraper = None
        self.tts = None
        self.cache = None

        self.initialize_modules()
        self.setup_ui()

    # ==========================================
    # MODULE INITIALIZATION
    # ==========================================
    def initialize_modules(self):

        try:
            self.stt = KannadaGovtAssistant()
            print("✅ STT Initialized")
        except Exception:
            print("❌ STT Initialization Failed")
            traceback.print_exc()

        try:
            self.scraper = SchemeScraper()
            print("✅ Scraper Initialized")
        except Exception:
            print("❌ Scraper Initialization Failed")
            traceback.print_exc()

        try:
            self.tts = PollyTTS()
            print("✅ TTS Initialized")
        except Exception:
            print("❌ TTS Initialization Failed")
            traceback.print_exc()

        try:
            self.cache = SchemeCache()
            print("✅ Cache Initialized")
        except Exception:
            print("❌ Cache Initialization Failed")
            traceback.print_exc()

    # ==========================================
    # UI SETUP
    # ==========================================
    def setup_ui(self):

        # Header
        header = ctk.CTkLabel(
            self.window,
            text="ಜನವಾಣಿ AI (JanVaani)",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#4da6ff"
        )
        header.pack(pady=20)

        # Chat Display
        self.chat_display = ctk.CTkTextbox(
            self.window,
            width=760,
            height=420,
            font=("Inter", 14),
            border_width=2
        )
        self.chat_display.pack(pady=10)
        self.chat_display.configure(state="disabled")

        # Status Label
        self.status_label = ctk.CTkLabel(
            self.window,
            text="● Ready",
            text_color="green",
            font=("Inter", 12)
        )
        self.status_label.pack(pady=5)

        # Record Button
        self.record_btn = ctk.CTkButton(
            self.window,
            text="🎤 Ask Me",
            command=self.start_processing,
            height=55,
            width=240,
            corner_radius=12,
            font=ctk.CTkFont(size=16, weight="bold")
        )
        self.record_btn.pack(pady=20)

    # ==========================================
    # THREAD-SAFE UI HELPERS
    # ==========================================
    def update_chat(self, sender, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"{sender}: {message}\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def set_status(self, text, color="white"):
        self.status_label.configure(text=f"● {text}", text_color=color)

    def enable_button(self):
        self.record_btn.configure(state="normal")

    def disable_button(self):
        self.record_btn.configure(state="disabled")

    # ==========================================
    # START PROCESS
    # ==========================================
    def start_processing(self):
        self.disable_button()
        threading.Thread(
            target=self.voice_pipeline_worker,
            daemon=True
        ).start()

    # ==========================================
    # VOICE PIPELINE WORKER
    # ==========================================
    def voice_pipeline_worker(self):

        try:
            # Validate Modules
            if not all([self.stt, self.scraper, self.tts, self.cache]):
                self.window.after(
                    0,
                    self.update_chat,
                    "System",
                    "Backend modules failed to initialize."
                )
                return

            # 1️⃣ Speech to Text
            self.window.after(0, self.set_status, "Listening...", "#ff4d4d")
            query = self.stt.listen_and_transcribe()

            if not query:
                self.window.after(
                    0,
                    self.update_chat,
                    "System",
                    "Voice not detected. Please try again."
                )
                return

            self.window.after(0, self.update_chat, "You", query)

            # 2️⃣ Check Cache
            self.window.after(0, self.set_status, "Checking Cache...", "#ffcc00")
            cached_info = self.cache.get_cached_scheme(query)

            if cached_info:
                info = cached_info
                self.window.after(
                    0,
                    self.update_chat,
                    "JanVaani",
                    "⚡ Found in local cache"
                )
            else:
                # 3️⃣ Scrape
                self.window.after(0, self.set_status, "Searching Govt Portals...", "#ff8000")
                info = self.scraper.scrape_scheme_details(query)

                if info:
                    self.cache.update_cache(query, str(info))

            # Safety fallback
            if not info:
                info = "Sorry, I could not find details for your query."

            # 4️⃣ Show Response
            self.window.after(0, self.update_chat, "Assistant", str(info))

            # 5️⃣ Text to Speech
            self.window.after(0, self.set_status, "Speaking...", "#3399ff")
            audio_file = self.tts.synthesize_speech(str(info))

            if audio_file:
                play_audio(audio_file)

        except Exception as e:
            traceback.print_exc()
            self.window.after(0, self.update_chat, "Error", str(e))

        finally:
            self.window.after(0, self.set_status, "Ready", "green")
            self.window.after(0, self.enable_button)

    # ==========================================
    # RUN APP
    # ==========================================
    def run(self):
        self.window.mainloop()


# ==========================================
# ENTRY POINT
# ==========================================
if __name__ == "__main__":
    app = JanVaaniGUI()
    app.run()