import pygame
from src.config import CONFIG

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.set_sound(CONFIG["sound_file"])
        self.set_volume(CONFIG["volume"])

    def set_sound(self, filepath):
        self.sound = pygame.mixer.Sound(filepath)

    def set_volume(self, volume):
        self.sound.set_volume(volume)

    def play(self):
        # play asynchronously, allow overlapping sounds
        self.sound.play()
