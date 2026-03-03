"""Data models for Sudoku Solver."""
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.grid import Grid


class SolveStatus(Enum):
    """Status of solving attempt."""
    COMPLETE = "complete"
    PARTIAL = "partial"
    ERROR = "error"


@dataclass
class SolveResult:
    """Result of a solving attempt."""
    status: SolveStatus
    grid: 'Grid'
    steps_taken: int
    cells_filled: int
    cells_remaining: int
    message: str


@dataclass
class DeductionStep:
    """A single deduction step during solving."""
    step_number: int
    row: int  # 0-8
    col: int  # 0-8
    value: int  # 1-9
    technique: str  # "naked_single", "hidden_single_row", etc.
