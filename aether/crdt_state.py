import json
import os

import logging
from typing import Dict, Any

class CRDTState:
    """
    Manages CRDT state persistence and merging for distributed systems.
    """
    def __init__(self, filename: str = 'crdt_state.json') -> None:
        self.filename = filename
        self.state: Dict[str, Any] = {}
        self.load()

    def update(self, key: str, value: Any) -> None:
        """Update the state and persist to disk."""
        self.state[key] = value
        logging.info(f"CRDTState updated: {key}={value}")
        self.save()

    def merge(self, other_state: Dict[str, Any]) -> None:
        """Merge another state into this one and persist."""
        for k, v in other_state.items():
            self.state[k] = v
        logging.info(f"CRDTState merged with: {other_state}")
        self.save()

    def save(self) -> None:
        """Save the current state to disk."""
        try:
            with open(self.filename, 'w') as f:
                json.dump(self.state, f)
        except Exception as e:
            logging.error(f"Failed to save CRDT state: {e}")

    def load(self) -> None:
        """Load the state from disk if available."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    self.state = json.load(f)
            except Exception as e:
                logging.error(f"Failed to load CRDT state: {e}")
