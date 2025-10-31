import time
import threading

class ClusterMonitor:
    def __init__(self, get_state_func):
        self.get_state = get_state_func
        self.running = True

    def start(self):
        def run():
            while self.running:
                state = self.get_state()
                print('Cluster State:', state)
                time.sleep(2)
        threading.Thread(target=run, daemon=True).start()

    def stop(self):
        self.running = False
