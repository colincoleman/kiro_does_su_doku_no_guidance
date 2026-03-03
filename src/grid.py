"""Grid representation for Sudoku puzzles."""
from typing import List, Set


class Grid:
    """Represents a 9x9 Sudoku grid with candidate tracking."""
    
    def __init__(self):
        """Initialize an empty 9x9 grid with full candidate sets."""
        # 9x9 array, 0 represents empty cell, 1-9 are values
        self.cells: List[List[int]] = [[0] * 9 for _ in range(9)]
        
        # Candidate sets for each cell (empty for filled cells)
        self.candidates: List[List[Set[int]]] = [
            [set(range(1, 10)) for _ in range(9)] for _ in range(9)
        ]
    
    def get_value(self, row: int, col: int) -> int:
        """Returns value at position (0 if empty)."""
        return self.cells[row][col]
    
    def set_value(self, row: int, col: int, value: int) -> None:
        """Sets value and clears candidates for that cell."""
        self.cells[row][col] = value
        if value != 0:
            self.candidates[row][col] = set()
    
    def get_candidates(self, row: int, col: int) -> Set[int]:
        """Returns candidate set for cell."""
        return self.candidates[row][col]
    
    def remove_candidate(self, row: int, col: int, value: int) -> None:
        """Removes value from cell's candidate set."""
        self.candidates[row][col].discard(value)
    
    def is_complete(self) -> bool:
        """Returns True if all cells are filled."""
        for row in range(9):
            for col in range(9):
                if self.cells[row][col] == 0:
                    return False
        return True
    
    def count_filled(self) -> int:
        """Returns number of filled cells."""
        count = 0
        for row in range(9):
            for col in range(9):
                if self.cells[row][col] != 0:
                    count += 1
        return count
    
    def get_row_values(self, row: int) -> List[int]:
        """Returns all non-zero values in row."""
        return [val for val in self.cells[row] if val != 0]
    
    def get_col_values(self, col: int) -> List[int]:
        """Returns all non-zero values in column."""
        return [self.cells[row][col] for row in range(9) if self.cells[row][col] != 0]
    
    def get_box_values(self, box_row: int, box_col: int) -> List[int]:
        """Returns all non-zero values in 3x3 box.
        
        Args:
            box_row: Box row index (0-2)
            box_col: Box column index (0-2)
        """
        values = []
        start_row = box_row * 3
        start_col = box_col * 3
        for row in range(start_row, start_row + 3):
            for col in range(start_col, start_col + 3):
                if self.cells[row][col] != 0:
                    values.append(self.cells[row][col])
        return values
