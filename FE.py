from pynput import keyboard
import winsound
import threading

FREQUENCIES = {
    'letter': 800,
    'number': 600,
    'space': 400,
    'enter': 1000,
    'special': 700,
    'default': 750
}

def get_key_type(key):
    try:
        if hasattr(key, 'char') and key.char:
            if key.char.isalpha():
                return 'letter'
            elif key.char.isdigit():
                return 'number'
            elif key.char == ' ':
                return 'space'
            else:
                return 'special'
    except AttributeError:
        pass

    if key == keyboard.Key.enter:
        return 'enter'
    elif key == keyboard.Key.space:
        return 'space'

    return 'default'

def play_sound(frequency):
    duration = 100
    winsound.Beep(frequency, duration)


def on_press(key):
    # Exit on ESC key!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    if key == keyboard.Key.esc:
        return False

    key_type = get_key_type(key)
    frequency = FREQUENCIES.get(key_type, FREQUENCIES['default'])

    sound_thread = threading.Thread(target=play_sound, args=(frequency,))
    sound_thread.daemon = True
    sound_thread.start()

def main():
    print("Key Sound Script")
    print("=" * 50)
    print("Press any key to hear a sound!")
    print("Press ESC to exit")
    print("=" * 50)

    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

if __name__ == "__main__":
    main()