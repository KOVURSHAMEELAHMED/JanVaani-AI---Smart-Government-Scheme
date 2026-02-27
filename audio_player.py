import pygame
import time

pygame.mixer.init()

def play_audio(file_path):
    try:
        pygame.mixer.music.stop()  # stop previous audio
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            time.sleep(0.1)

    except Exception as e:
        print(f"Audio play error: {e}")