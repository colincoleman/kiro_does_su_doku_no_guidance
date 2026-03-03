"""Validator for verifying Sudoku solution correctness."""
from typing import Optional, Tuple
from src.grid import Grid
from src.errors import ValidationError
from src.result import Result, Ok, Err


class Validator:
    """Verifies that a Sudoku solution satisfies all constraints."""
    
    def validate_solution(self, grid: Grid, original_grid: Grid) -> Result[None, ValidationError]:
        """
        Verifies solution satisfies all Sudoku constraints and preserves original values.
        
        Validates:
        - All originally given values remain unchanged (Requirement 6.4)
        - Each row contains digits 1-9 exactly once (Requirement 6.1)
        - Each column contains digits 1-9 exactly once (Requirement 6.2)
        - Each 3x3 box contains digits 1-9 exactly once (Requirement 6.3)
        
        Args:
            grid: The solved or partially solved grid to validate
            original_grid: The original puzzle grid with given values
            
        Returns:
            Result with None on success or ValidationError on failure (Requirement 6.5)
        """
        # Check original values preserved first (most fundamental check)
        is_valid, location = self._check_original_values(grid, original_grid)
        if not is_valid:
            return Err(ValidationError(
                message="Solution validation failed: original given values were modified",
                constraint_type="original_values",
                location=location
            ))
        
        # Check rows
        is_valid, location = self._check_rows(grid)
        if not is_valid:
            return Err(ValidationError(
                message="Solution validation failed: row contains duplicate or missing values",
                constraint_type="row",
                location=location
            ))
        
        # Check columns
        is_valid, location = self._check_columns(grid)
        if not is_valid:
            return Err(ValidationError(
                message="Solution validation failed: column contains duplicate or missing values",
                constraint_type="column",
                location=location
            ))
        
        # Check 3x3 boxes
        is_valid, location = self._check_boxes(grid)
        if not is_valid:
            return Err(ValidationError(
                message="Solution validation failed: box contains duplicate or missing values",
                constraint_type="box",
                location=location
            ))
        
        return Ok(None)
    
    def _check_rows(self, grid: Grid) -> tuple[bool, Optional[Tuple[int, int]]]:
        """
        Verifies each row contains 1-9 exactly once.
        
        Validates: Requirement 6.1
        
        Args:
            grid: The grid to validate
            
        Returns:
            Tuple of (is_valid, location) where location is (row, col) of first error or None
        """
        for row in range(9):
            values = grid.get_row_values(row)
            # Check if row has exactly 9 values and they are all unique 1-9
            if len(values) != 9 or set(values) != set(range(1, 10)):
                return False, (row, 0)
        return True, None
    
    def _check_columns(self, grid: Grid) -> tuple[bool, Optional[Tuple[int, int]]]:
        """
        Verifies each column contains 1-9 exactly once.
        
        Validates: Requirement 6.2
        
        Args:
            grid: The grid to validate
            
        Returns:
            Tuple of (is_valid, location) where location is (row, col) of first error or None
        """
        for col in range(9):
            values = grid.get_col_values(col)
            # Check if column has exactly 9 values and they are all unique 1-9
            if len(values) != 9 or set(values) != set(range(1, 10)):
                return False, (0, col)
        return True, None
    
    def _check_boxes(self, grid: Grid) -> tuple[bool, Optional[Tuple[int, int]]]:
        """
        Verifies each 3x3 box contains 1-9 exactly once.
        
        Validates: Requirement 6.3
        
        Args:
            grid: The grid to validate
            
        Returns:
            Tuple of (is_valid, location) where location is (row, col) of first error or None
        """
        for box_row in range(3):
            for box_col in range(3):
                values = grid.get_box_values(box_row, box_col)
                # Check if box has exactly 9 values and they are all unique 1-9
                if len(values) != 9 or set(values) != set(range(1, 10)):
                    # Return top-left corner of the box as location
                    return False, (box_row * 3, box_col * 3)
        return True, None
    
    def _check_original_values(self, grid: Grid, original: Grid) -> tuple[bool, Optional[Tuple[int, int]]]:
        """
        Verifies given values remain unchanged.
        
        Validates: Requirement 6.4
        
        Args:
            grid: The current grid state
            original: The original puzzle grid
            
        Returns:
            Tuple of (is_valid, location) where location is (row, col) of first error or None
        """
        for row in range(9):
            for col in range(9):
                original_value = original.get_value(row, col)
                # If there was an original value, it must match current value
                if original_value != 0:
                    if grid.get_value(row, col) != original_value:
                        return False, (row, col)
        return True, None
