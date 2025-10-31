import logging
try:
    import yaml
except ImportError:
    yaml = None
import os

def setup_logging(config_path='config/settings.yaml'):
    if os.path.exists(config_path):
        if yaml is None:
            raise ImportError("PyYAML is not installed. Please install it with 'pip install pyyaml'.")
        with open(config_path) as f:
            config = yaml.safe_load(f)
        log_file = config.get('logging', {}).get('file', 'aether.log')
        log_level = getattr(logging, config.get('logging', {}).get('level', 'INFO'))
    else:
        log_file = 'aether.log'
        log_level = logging.INFO
    logging.basicConfig(filename=log_file, level=log_level,
                        format='%(asctime)s %(levelname)s %(message)s')
    return logging.getLogger('aether')
