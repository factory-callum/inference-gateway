import json
import math
import time
from dataclasses import dataclass
from pathlib import Path

WEIGHTS_DIR = Path(__file__).parent / "weights"

# In production the checkpoint is downloaded from the model registry and
# deserialized, which takes about a second. The sleep reproduces that cost locally.
CHECKPOINT_LOAD_SECONDS = 1.0


@dataclass(frozen=True)
class SentimentModel:
    version: str
    bias: float
    weights: dict[str, float]

    def predict(self, text: str) -> tuple[str, float]:
        tokens = (t.strip(".,!?\"'").lower() for t in text.split())
        logit = self.bias + sum(self.weights.get(t, 0.0) for t in tokens)
        p = 1 / (1 + math.exp(-logit))
        if p >= 0.5:
            return "positive", round(p, 4)
        return "negative", round(1 - p, 4)


def load_model(name: str = "sentiment-v2") -> SentimentModel:
    time.sleep(CHECKPOINT_LOAD_SECONDS)
    data = json.loads((WEIGHTS_DIR / f"{name}.json").read_text())
    return SentimentModel(version=data["version"], bias=data["bias"], weights=data["weights"])
