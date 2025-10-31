import os
import json
import matplotlib.pyplot as plt
from collections import defaultdict

def load_task_history(output_dir='task_outputs'):
    history = defaultdict(list)
    for fname in os.listdir(output_dir):
        if fname.endswith('_output.json'):
            with open(os.path.join(output_dir, fname), 'r') as f:
                data = json.load(f)
                history[data['id']].append({
                    'status': data['status'],
                    'output': data['output']
                })
    return history

def plot_task_status(history):
    fig, ax = plt.subplots()
    for i, (task_id, events) in enumerate(history.items()):
        y = [i] * len(events)
        x = list(range(len(events)))
        status = [e['status'] for e in events]
        ax.plot(x, y, marker='o', label=f'{task_id}: {status[-1]}')
    ax.set_yticks(range(len(history)))
    ax.set_yticklabels(list(history.keys()))
    ax.set_xlabel('Event')
    ax.set_title('Task Execution Timeline')
    ax.legend()
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    history = load_task_history()
    plot_task_status(history)
