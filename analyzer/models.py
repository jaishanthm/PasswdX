from dataclasses import dataclass

@dataclass
class ValidationResult:
    length: bool
    uppercase: bool
    lowercase: bool
    number: bool
    special: bool

@dataclass
class ScoreResult:
    score: int
    strength: str
