"""Public API with one packaged default; no changes to the frozen engine."""
from importlib.resources import files
import json
from ._engine.gym_api import *
from ._engine.gym_api import FabEnv as _LegacyFabEnv
from .model import FabConfig

class FabEnv(_LegacyFabEnv):
    """Use the bundled configuration by default, preserving explicit overrides."""
    def __init__(self, config=None, config_path=None, max_queue_len=32):
        if config is None and config_path is None:
            data = files("mimac2026").joinpath("data").joinpath("fab_config.json")
            config = FabConfig(json.loads(data.read_bytes()))
        super().__init__(config=config, config_path=config_path, max_queue_len=max_queue_len)
