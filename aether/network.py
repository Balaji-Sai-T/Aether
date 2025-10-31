import socket
import threading
import json

class NodeCommunicator:
    def __init__(self, port):
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(('0.0.0.0', port))
        self.running = True
        self.handlers = []

    def send(self, message, addr):
        self.sock.sendto(json.dumps(message).encode(), addr)

    def add_handler(self, handler):
        self.handlers.append(handler)

    def listen(self):
        def run():
            while self.running:
                data, addr = self.sock.recvfrom(4096)
                msg = json.loads(data.decode())
                for handler in self.handlers:
                    handler(msg, addr)
        threading.Thread(target=run, daemon=True).start()

    def stop(self):
        self.running = False
        self.sock.close()
