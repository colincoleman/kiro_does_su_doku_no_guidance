"""Unit tests for Validator class."""
import pytest
from src.validator import Validator
from src.grid import Grid
from src.errors import ValidationError
from src.result import Ok, Err


class TestValidator:
    """Tests for the Validator class."""
    
    def test_validate_complete_valid_solution(self):
        """Test validation of a complete, valid Sudoku solution."""
        # Feature: sudoku-solver, Requirement 6.1, 6.2, 6.3, 6.4
        validator = Validator()
        
        # Create a valid solved grid
        grid = Grid()
        solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, solution[row][col])
        
        # Create original grid (same as solution for this test)
        original = Grid()
        for row in range(9):
            for col in range(9):
                original.set_value(row, col, solution[row][col])
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Ok)
    
    def test_validate_invalid_row(self):
        """Test validation fails when a row has duplicate values."""
        # Feature: sudoku-solver, Requirement 6.1, 6.5
        validator = Validator()
        
        # Create a grid with invalid row (duplicate 5 in first row)
        grid = Grid()
        invalid_solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 5],  # Two 5s, missing 2
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, invalid_solution[row][col])
        
        original = Grid()
        for row in range(9):
            for col in range(9):
                original.set_value(row, col, invalid_solution[row][col])
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        assert result.error.constraint_type == "row"
    
    def test_validate_invalid_column(self):
        """Test validation fails when a column has duplicate values."""
        # Feature: sudoku-solver, Requirement 6.2, 6.5
        validator = Validator()
        
        # Create a valid solution first
        grid = Grid()
        valid_solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        # Now swap two cells in the same column but different rows to create column duplicate
        # Swap (0,0) with (1,0): changes column 0 from [5,6,1,8,4,7,9,2,3] to [6,6,1,8,4,7,9,2,3]
        # But this breaks rows, so we need to swap entire values
        # Better: swap (0,0)=5 with (0,1)=3, and (1,0)=6 with (1,1)=7
        # This keeps rows valid but creates column issues
        valid_solution[0][0], valid_solution[0][1] = valid_solution[0][1], valid_solution[0][0]  # row 0: [3,5,...]
        valid_solution[1][0], valid_solution[1][1] = valid_solution[1][1], valid_solution[1][0]  # row 1: [7,6,...]
        # Now column 0 is [3,7,1,8,4,7,9,2,3] - has duplicate 3 and 7, missing 5 and 6
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, valid_solution[row][col])
        
        original = Grid()
        for row in range(9):
            for col in range(9):
                original.set_value(row, col, valid_solution[row][col])
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        assert result.error.constraint_type == "column"
    
    def test_validate_invalid_box(self):
        """Test validation fails when a 3x3 box has duplicate values."""
        # Feature: sudoku-solver, Requirement 6.3, 6.5
        validator = Validator()
        
        # Create a grid with invalid box by swapping values within rows
        # This keeps rows and columns valid but breaks box constraint
        grid = Grid()
        invalid_solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        # Swap columns 0 and 3 to break box constraint while keeping rows/cols valid
        for row in range(9):
            invalid_solution[row][0], invalid_solution[row][3] = invalid_solution[row][3], invalid_solution[row][0]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, invalid_solution[row][col])
        
        original = Grid()
        for row in range(9):
            for col in range(9):
                original.set_value(row, col, invalid_solution[row][col])
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        assert result.error.constraint_type == "box"
    
    def test_validate_original_values_changed(self):
        """Test validation fails when original given values are modified."""
        # Feature: sudoku-solver, Requirement 6.4, 6.5
        validator = Validator()
        
        # Create original grid with some given values
        original = Grid()
        original.set_value(0, 0, 5)
        original.set_value(0, 1, 3)
        original.set_value(1, 0, 6)
        
        # Create a valid complete solution
        grid = Grid()
        solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, solution[row][col])
        
        # Now modify an original value in the grid
        grid.set_value(0, 0, 9)  # Change from 5 to 9
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        assert result.error.constraint_type == "original_values"
    
    def test_validate_empty_cells_in_complete_check(self):
        """Test validation fails when grid is incomplete (has empty cells)."""
        # Feature: sudoku-solver, Requirement 6.1
        validator = Validator()
        
        # Create a grid with an empty cell
        grid = Grid()
        solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 2],
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 0]  # Empty cell at (8, 8)
        ]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, solution[row][col])
        
        original = Grid()
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        # Will fail on row check since row doesn't have all 1-9
        assert result.error.constraint_type == "row"
    
    def test_validation_error_includes_location(self):
        """Test that ValidationError includes location information."""
        # Feature: sudoku-solver, Requirement 6.5
        validator = Validator()
        
        # Test row error with location
        grid = Grid()
        invalid_solution = [
            [5, 3, 4, 6, 7, 8, 9, 1, 5],  # Row 0: Two 5s, missing 2
            [6, 7, 2, 1, 9, 5, 3, 4, 8],
            [1, 9, 8, 3, 4, 2, 5, 6, 7],
            [8, 5, 9, 7, 6, 1, 4, 2, 3],
            [4, 2, 6, 8, 5, 3, 7, 9, 1],
            [7, 1, 3, 9, 2, 4, 8, 5, 6],
            [9, 6, 1, 5, 3, 7, 2, 8, 4],
            [2, 8, 7, 4, 1, 9, 6, 3, 5],
            [3, 4, 5, 2, 8, 6, 1, 7, 9]
        ]
        
        for row in range(9):
            for col in range(9):
                grid.set_value(row, col, invalid_solution[row][col])
        
        original = Grid()
        for row in range(9):
            for col in range(9):
                original.set_value(row, col, invalid_solution[row][col])
        
        result = validator.validate_solution(grid, original)
        assert isinstance(result, Err)
        assert result.error.constraint_type == "row"
        assert result.error.location is not None
        assert result.error.location == (0, 0)  # First row has the error
        
        # Test original values error with location
        original2 = Grid()
        original2.set_value(0, 0, 5)
        original2.set_value(0, 1, 3)
        
        grid2 = Grid()
        for row in range(9):
            for col in range(9):
                grid2.set_value(row, col, invalid_solution[row][col])
        
        # Modify an original value
        grid2.set_value(0, 0, 9)  # Changed from 5 to 9
        
        result2 = validator.validate_solution(grid2, original2)
        assert isinstance(result2, Err)
        assert result2.error.constraint_type == "original_values"
        assert result2.error.location is not None
        assert result2.error.location == (0, 0)  # Location of modified value
