class ResourceScheduler:
    def __init__(self, nodes):
        self.nodes = nodes  # {node_id: {'cpu': int, 'mem': int}}

    def select_node(self, task):
        # Assign task to node with most available CPU/mem
        best = None
        for node_id, res in self.nodes.items():
            if best is None or (res['cpu'] > self.nodes[best]['cpu'] and res['mem'] > self.nodes[best]['mem']):
                best = node_id
        return best
