from dataclasses import dataclass
from pathlib import Path


@dataclass
class MoveSpec:
    source: Path
    destination: Path
