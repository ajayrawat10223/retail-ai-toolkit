import sys
from pathlib import Path

# Add src folder to Python path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from models.gpt_client import GPTClient


class ModelInterface:
    """
    Central interface for selecting the active LLM.
    """

    def __init__(self):
        self.client = GPTClient()

    def generate(self, prompt: str):
        return self.client.generate(prompt)