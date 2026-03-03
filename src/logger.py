"""Solution logging for Sudoku Solver."""
from typing import List
from src.models import DeductionStep


class SolutionLogger:
    """Records each deduction step during solving."""
    
    def __init__(self):
        """Initialize empty log."""
        self._log: List[DeductionStep] = []
        self._step_counter: int = 0
    
    def log_deduction(
        self,
        row: int,
        col: int,
        value: int,
        technique: str
    ) -> None:
        """Records a single deduction step.
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: Deduced value (1-9)
            technique: Name of deduction technique used
        """
        self._step_counter += 1
        step = DeductionStep(
            step_number=self._step_counter,
            row=row,
            col=col,
            value=value,
            technique=technique
        )
        self._log.append(step)
    
    def get_log(self) -> List[DeductionStep]:
        """Returns complete log in chronological order."""
        return self._log.copy()
