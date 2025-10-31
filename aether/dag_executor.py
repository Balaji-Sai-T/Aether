import json
from aether.task_model import DAGTaskNode
from aether.task_executor import LocalTaskExecutor
from aether.task_registry import TaskRegistry

class DAGExecutor:
    def __init__(self, registry=None, node_id='node1', port=9001):
        from aether.network import NodeCommunicator
        from crdt_state import CRDTState
        from fault_tolerance import FaultTolerance
        from resource_scheduler import ResourceScheduler
        from monitor import ClusterMonitor
        self.registry = registry or TaskRegistry()
        self.executor = LocalTaskExecutor(self.registry)
        self.node_id = node_id
        self.crdt = CRDTState()
        self.fault = FaultTolerance()
        self.resources = {node_id: {'cpu': 4, 'mem': 8}}
        self.scheduler = ResourceScheduler(self.resources)
        self.communicator = NodeCommunicator(port)
        self.monitor = ClusterMonitor(lambda: self.crdt.state)
        self.communicator.listen()
        self.monitor.start()

    def execute_dag(self, dag_json):
        import random
        dag_nodes = [DAGTaskNode.from_json(json.dumps(node)) for node in json.loads(dag_json)]
        completed = set()
        node_owners = {node.node_id: '' for node in dag_nodes}
        while len(completed) < len(dag_nodes):
            for node in dag_nodes:
                if node.node_id in completed:
                    continue
                if all(dep in completed for dep in node.dependencies):
                    # Resource-aware scheduling
                    owner = self.scheduler.select_node(node)
                    if owner is None:
                        owner = 'unassigned'
                    node_owners[node.node_id] = owner
                    if owner != 'unassigned':
                        print(f"Task {node.node_id} assigned to {owner} (CPU={self.resources[owner]['cpu']} Mem={self.resources[owner]['mem']})")
                        # Gossip task assignment
                        self.crdt.update(node.node_id, owner)
                        self.communicator.send({'task': node.node_id, 'owner': owner}, ('127.0.0.1', 9002))
                        # Execute and log
                        self.executor.run_task(node)
                        completed.add(node.node_id)
                        self.fault.log_task(owner, node.node_id, node.status)
                        print(f"Task {node.node_id} completed with status {node.status}")
                    else:
                        print(f"Task {node.node_id} could not be assigned to any node.")
            # Monitor cluster state
            print("Gossip: Task ownership:", self.crdt.state)
            # Fault recovery: randomly re-queue a completed task
            if random.random() < 0.1 and completed:
                failed_task = random.choice(list(completed))
                completed.remove(failed_task)
                node_owners[failed_task] = ''
                self.crdt.update(failed_task, '')
                print(f"Fault: Task {failed_task} re-queued due to node loss")
