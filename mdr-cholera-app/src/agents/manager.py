import logging
import time
from typing import Any, Dict, List, Optional
from src.llm_manager import LLMManager

logger = logging.getLogger(__name__)


class MasterManagerAgent:
    """Master Manager Agent coordinates overall discovery timeline, checkpoints, and LLM usage."""

    def __init__(self, llm_manager: LLMManager, blackboard: Optional[Dict[str, Any]] = None):
        self.llm = llm_manager
        self.blackboard = blackboard if blackboard is not None else {}
        self.checkpoint_completed: Dict[str, Any] = {}

    def coordinate_discovery(self, disease: str, target: str, num_peptides: int) -> Dict[str, Any]:
        """Accepts prompts and registers the run metadata onto the shared blackboard."""
        logger.info(f"[Manager] Coordinating discovery run for disease: '{disease}', target: '{target}'")
        self.blackboard.update({
            "disease": disease,
            "target": target,
            "num_peptides": num_peptides,
            "start_time": time.time(),
            "status": "running"
        })
        return self.blackboard
