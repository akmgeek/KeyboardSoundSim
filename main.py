from src.sound_manager import SoundManager
from src.keyboard_listener import KeyboardListener

def main():
    print("🔊 Keyboard Sound Simulator running... (Press ESC to stop)")

    sound_manager = SoundManager()
    listener = KeyboardListener(sound_manager)

    listener.run()

if __name__ == "__main__":
    main()
