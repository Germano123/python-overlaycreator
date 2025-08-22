from pynput import keyboard

def on_press(key):
    print(f"Tecla pressionada: {key}")

listener = keyboard.Listener(on_press=on_press)
listener.start()
