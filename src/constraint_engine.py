"""Constraint-based solving engine for Sudoku puzzles."""
from src.grid import Grid
from src.logger import SolutionLogger
from src.models import SolveResult, SolveStatus


class ConstraintEngine:
    """Applies logical deduction techniques to solve Sudoku puzzles."""
    
    def __init__(self, grid: Grid, logger: SolutionLogger):
        """Initialize with puzzle grid and logger.
        
        Args:
            grid: The Sudoku grid to solve
            logger: Logger for recording deduction steps
        """
        self.grid = grid
        self.logger = logger
    
    def _update_candidates(self) -> None:
        """Updates candidate sets for all empty cells based on constraints.
        
        For each empty cell, calculates candidates as values (1-9) that do not
        appear in the cell's row, column, or 3x3 box.
        
        Validates: Requirements 2.1
        """
        for row in range(9):
            for col in range(9):
                # Skip filled cells
                if self.grid.get_value(row, col) != 0:
                    continue
                
                # Get values that are already used in row, column, and box
                row_values = set(self.grid.get_row_values(row))
                col_values = set(self.grid.get_col_values(col))
                box_row = row // 3
                box_col = col // 3
                box_values = set(self.grid.get_box_values(box_row, box_col))
                
                # Candidates are values not in row, column, or box
                forbidden = row_values | col_values | box_values
                candidates = set(range(1, 10)) - forbidden
                
                # Update the cell's candidate set
                self.grid.candidates[row][col] = candidates

    def _apply_naked_single(self) -> bool:
        """Finds cells with exactly one candidate and deduces their values.

        A naked single is a cell that has only one possible candidate value
        remaining after constraint propagation.

        Returns:
            True if at least one deduction was made, False otherwise

        Validates: Requirements 2.2
        """
        made_progress = False

        for row in range(9):
            for col in range(9):
                # Skip filled cells
                if self.grid.get_value(row, col) != 0:
                    continue

                candidates = self.grid.get_candidates(row, col)

                # Check if this cell has exactly one candidate
                if len(candidates) == 1:
                    value = next(iter(candidates))

                    # Set the cell value
                    self.grid.set_value(row, col, value)

                    # Propagate the deduction to update candidates
                    self._propagate_deduction(row, col, value)

                    # Log the deduction
                    self.logger.log_deduction(
                        row=row,
                        col=col,
                        value=value,
                        technique="naked_single"
                    )

                    made_progress = True

        return made_progress

    def _apply_hidden_single(self) -> bool:
        """Finds candidates appearing once in row/col/box and deduces their values.

        A hidden single is a candidate value that appears in only one cell
        within a row, column, or 3x3 box, even if that cell has other candidates.

        Returns:
            True if at least one deduction was made, False otherwise

        Validates: Requirements 2.3, 2.4, 2.5
        """
        made_progress = False

        # Check rows for hidden singles
        for row in range(9):
            # Count occurrences of each candidate in this row
            candidate_positions = {}  # candidate -> list of column positions
            
            for col in range(9):
                if self.grid.get_value(row, col) == 0:
                    for candidate in self.grid.get_candidates(row, col):
                        if candidate not in candidate_positions:
                            candidate_positions[candidate] = []
                        candidate_positions[candidate].append(col)
            
            # Find candidates that appear in only one cell
            for candidate, positions in candidate_positions.items():
                if len(positions) == 1:
                    col = positions[0]
                    self.grid.set_value(row, col, candidate)
                    self._propagate_deduction(row, col, candidate)
                    self.logger.log_deduction(
                        row=row,
                        col=col,
                        value=candidate,
                        technique="hidden_single_row"
                    )
                    made_progress = True

        # Check columns for hidden singles
        for col in range(9):
            # Count occurrences of each candidate in this column
            candidate_positions = {}  # candidate -> list of row positions
            
            for row in range(9):
                if self.grid.get_value(row, col) == 0:
                    for candidate in self.grid.get_candidates(row, col):
                        if candidate not in candidate_positions:
                            candidate_positions[candidate] = []
                        candidate_positions[candidate].append(row)
            
            # Find candidates that appear in only one cell
            for candidate, positions in candidate_positions.items():
                if len(positions) == 1:
                    row = positions[0]
                    self.grid.set_value(row, col, candidate)
                    self._propagate_deduction(row, col, candidate)
                    self.logger.log_deduction(
                        row=row,
                        col=col,
                        value=candidate,
                        technique="hidden_single_column"
                    )
                    made_progress = True

        # Check boxes for hidden singles
        for box_row in range(3):
            for box_col in range(3):
                # Count occurrences of each candidate in this box
                candidate_positions = {}  # candidate -> list of (row, col) tuples
                
                start_row = box_row * 3
                start_col = box_col * 3
                
                for row in range(start_row, start_row + 3):
                    for col in range(start_col, start_col + 3):
                        if self.grid.get_value(row, col) == 0:
                            for candidate in self.grid.get_candidates(row, col):
                                if candidate not in candidate_positions:
                                    candidate_positions[candidate] = []
                                candidate_positions[candidate].append((row, col))
                
                # Find candidates that appear in only one cell
                for candidate, positions in candidate_positions.items():
                    if len(positions) == 1:
                        row, col = positions[0]
                        self.grid.set_value(row, col, candidate)
                        self._propagate_deduction(row, col, candidate)
                        self.logger.log_deduction(
                            row=row,
                            col=col,
                            value=candidate,
                            technique="hidden_single_box"
                        )
                        made_progress = True

        return made_progress
    def _propagate_deduction(self, row: int, col: int, value: int) -> None:
        """Updates candidates after deducing a cell value.

        When a cell is deduced to have a specific value, that value must be
        removed from the candidate sets of all cells in the same row, column,
        and 3x3 box.

        Args:
            row: Row index of the deduced cell (0-8)
            col: Column index of the deduced cell (0-8)
            value: The deduced value (1-9)

        Validates: Requirements 2.6
        """
        # Remove value from all cells in the same row
        for c in range(9):
            if c != col:
                self.grid.remove_candidate(row, c, value)

        # Remove value from all cells in the same column
        for r in range(9):
            if r != row:
                self.grid.remove_candidate(r, col, value)

        # Remove value from all cells in the same 3x3 box
        box_row = row // 3
        box_col = col // 3
        start_row = box_row * 3
        start_col = box_col * 3

        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                # Skip the deduced cell itself
                if r != row or c != col:
                    self.grid.remove_candidate(r, c, value)

    def solve(self) -> SolveResult:
        """Applies deduction techniques until solved or stuck.

        Iteratively applies naked single and hidden single techniques,
        updating candidates and propagating constraints after each deduction.
        Stops when the puzzle is complete or no progress can be made.

        Returns:
            SolveResult indicating success, partial solution, or error

        Validates: Requirements 2.7, 4.1, 4.2, 4.3, 4.4
        """
        initial_filled = self.grid.count_filled()

        while not self.grid.is_complete():
            # Update candidates for all empty cells
            self._update_candidates()

            made_progress = False

            # Try naked single technique
            if self._apply_naked_single():
                made_progress = True
                # After deductions, we need to update candidates again
                # before trying the next technique
                continue

            # Try hidden single technique
            if self._apply_hidden_single():
                made_progress = True
                continue

            # If no technique made progress, puzzle is unsolvable by logic
            if not made_progress:
                cells_filled = self.grid.count_filled()
                cells_remaining = 81 - cells_filled
                steps_taken = len(self.logger.get_log())

                return SolveResult(
                    status=SolveStatus.PARTIAL,
                    grid=self.grid,
                    steps_taken=steps_taken,
                    cells_filled=cells_filled,
                    cells_remaining=cells_remaining,
                    message=f"Unsolvable by logic: {cells_filled} filled, {cells_remaining} remaining"
                )

        # Puzzle is complete
        cells_filled = self.grid.count_filled()
        steps_taken = len(self.logger.get_log())

        return SolveResult(
            status=SolveStatus.COMPLETE,
            grid=self.grid,
            steps_taken=steps_taken,
            cells_filled=cells_filled,
            cells_remaining=0,
            message="Puzzle solved successfully"
        )




