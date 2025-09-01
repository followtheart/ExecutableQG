import os
from typing import Dict, Any

class Provider:
    name = "stub"
    def generate(self, template: str, context: Dict[str, Any]) -> str:
        # Deterministic, template-only generator
        return template.format(**context)

def get_provider():
    # Plug in real providers by extending this
    prov = os.environ.get("REX_LLM", "stub").lower()
    # Add conditional imports for real providers here if needed
    return Provider()