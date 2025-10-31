
from aether.core import AetherCore
from aether.advanced import AdvancedModule
from aether.dag import DAGNode
import json

from aether.dag_executor import DAGExecutor

def main():
    """
    Main entry point for the Aether Project.
    Initializes core modules, demonstrates DAG structure, and executes a sample DAG.
    """
    import logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')
    try:
        logging.info("Welcome to the Aether Project!")
        core = AetherCore({"phase": "1"})
        core.run()

        # Phase 2: Use AdvancedModule
        adv = AdvancedModule([1, 2, 3])
        adv.run()

        # DAGNode example
        node_a = DAGNode("A", data="Start")
        node_b = DAGNode("B", data="Process")
        node_c = DAGNode("C", data="End")
        node_a.add_child(node_b)
        node_b.add_child(node_c)
        logging.info(f"DAG Structure: {node_a}, {node_b}, {node_c}")

        # Phase 2: Task Execution Engine demo
        dag_json = json.dumps([
            {
                "id": "task1",
                "dependencies": [],
                "payload": {"command": "echo Hello from task1"},
                "resources": {}
            },
            {
                "id": "task2",
                "dependencies": ["task1"],
                "payload": {"command": "echo Task2 after task1"},
                "resources": {}
            }
        ])
        logging.info("Submitting DAG for execution...")
        dag_executor = DAGExecutor()
        dag_executor.execute_dag(dag_json)
    except Exception as e:
        logging.error(f"Error in main: {e}", exc_info=True)

if __name__ == "__main__":
    main()
