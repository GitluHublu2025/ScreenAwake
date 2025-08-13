import ctypes
import time

# Constants for mouse event
MOUSEEVENTF_MOVE = 0x0001

def keep_awake():
    # Get handle to user32.dll
    user32 = ctypes.windll.user32

    while True:
        # Move mouse by (1, 0) and back to prevent sleep
        user32.mouse_event(MOUSEEVENTF_MOVE, 1, 0, 0, 0)
        user32.mouse_event(MOUSEEVENTF_MOVE, -1, 0, 0, 0)

        # Wait 60 seconds before next action
        time.sleep(60)

if __name__ == "__main__":
    print("Keeping Windows awake... Press Ctrl+C to stop.")
    try:
        keep_awake()
    except KeyboardInterrupt:
        print("\nStopped.")
