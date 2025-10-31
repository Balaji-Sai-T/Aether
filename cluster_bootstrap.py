# Cluster bootstrap code (static nodes)

NODES = [
    {"id": "node1", "ip": "127.0.0.1", "role": "core"},
    {"id": "node2", "ip": "127.0.0.1", "role": "agent"},
    {"id": "node3", "ip": "127.0.0.1", "role": "scheduler"}
]

def bootstrap_cluster(nodes):
    print("Bootstrapping cluster with static nodes:")
    for node in nodes:
        print(f"Node {node['id']} ({node['role']}) at {node['ip']}")

if __name__ == "__main__":
    bootstrap_cluster(NODES)
