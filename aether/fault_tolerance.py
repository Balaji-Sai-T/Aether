import os
import json

class FaultTolerance:
    def __init__(self, log_dir='task_logs'):
        self.log_dir = log_dir
        os.makedirs(log_dir, exist_ok=True)

    def log_task(self, node_id, task_id, status):
        log_file = os.path.join(self.log_dir, f'{node_id}_log.json')
        logs = []
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                logs = json.load(f)
        logs.append({'task_id': task_id, 'status': status})
        with open(log_file, 'w') as f:
            json.dump(logs, f)

    def get_logs(self, node_id):
        log_file = os.path.join(self.log_dir, f'{node_id}_log.json')
        if os.path.exists(log_file):
            with open(log_file, 'r') as f:
                return json.load(f)
        return []
