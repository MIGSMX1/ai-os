# kernel.py - MIGSMX1 v0.1
import time, threading

class MIGSMX1:
    def __init__(self):
        self.memory = []
        self.running = True
        print("MIGSMX1 Boot Sequence: ONLINE")

    def listen(self):
        while self.running:
            try:
                text = input("You: ")
                if text.lower() in ["quit", "exit"]: break
                self.process(text)
            except: pass
            time.sleep(0.1)

    def process(self, input_text):
        print(f"[MIGSMX1] Heard: {input_text}")
        self.memory.append(input_text)
        response = f"I remember: {input_text}. Anything else?"
        print(f"[MIGSMX1] {response}")

    def proactive(self):
        while self.running:
            if len(self.memory) > 2:
                print(f"[MIGSMX1] You've said {len(self.memory)} things. Want a summary?")
            time.sleep(10)

    def start(self):
        threading.Thread(target=self.listen, daemon=True).start()
        threading.Thread(target=self.proactive, daemon=True).start()
        try:
            while True: time.sleep(1)
        except KeyboardInterrupt:
            print("\nMIGSMX1: Shutting down...")

if __name__ == "__main__":
    os = MIGSMX1()
    os.start()