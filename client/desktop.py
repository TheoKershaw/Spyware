import base64
import io
import time
import mss
from PIL import Image
import socketio

SERVER_URL = "http://127.0.0.1:5000"

sio = socketio.Client(reconnection=False)

@sio.event
def connect():
    print("Connected to Flask server")

@sio.event
def disconnect():
    print("Disconnected from server")

def stream_screen():
    with mss.mss() as sct:
        monitors = sct.monitors[1:]  # [0] is all screens combined, so skip it
        print(f"Streaming {len(monitors)} monitor(s)")
        while sio.connected:
            started = time.monotonic()
            for i, monitor in enumerate(monitors, start=1):
                screenshot = sct.grab(monitor)
                img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
                img.thumbnail((1280, 720))

                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=60)
                b64_frame = base64.b64encode(buf.getvalue()).decode("utf-8")

                sio.emit("screen_frame", {"monitor": i, "image": b64_frame})
            time.sleep(max(0, 0.1 - (time.monotonic() - started)))

if __name__ == "__main__":
    while True:
        try:
            sio.connect(SERVER_URL)
            stream_screen()
        except Exception as e:
            print(f"Connection error: {e}. Retrying in 3s...")
        finally:
            if sio.connected:
                sio.disconnect()
        time.sleep(3)