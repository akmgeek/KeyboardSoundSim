from pynput import keyboard
from src.sound_manager import SoundManager

class KeyboardListener:
    def __init__(self, sound_manager: SoundManager):
        self.sound_manager = sound_manager

    def on_press(self, key):
        try:
            self.sound_manager.play()
        except Exception as e:
            print(f"Error playing sound: {e}")

    def run(self):
        with keyboard.Listener(on_press=self.on_press) as listener:
            listener.join()
