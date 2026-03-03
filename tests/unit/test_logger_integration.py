"""Integration tests for SolutionLogger with ConstraintEngine."""
import pytest
from src.grid import Grid
from src.logger import SolutionLogger
from src.constraint_engine import ConstraintEngine
from src.models import SolveStatus


def test_logger_records_deductions_during_solving():
    """Test that logger records all deductions made during solving."""
    # Create a valid Sudoku puzzle with a few empty cells
    grid = Grid()
    
    # Use a valid complete Sudoku solution and remove a few cells
    values = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    
    # Leave a few cells empty
    empty_cells = [(0, 2), (1, 3), (2, 5)]
    
    for row in range(9):
        for col in range(9):
            if (row, col) not in empty_cells:
                grid.set_value(row, col, values[row][col])
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Solve the puzzle
    result = engine.solve()
    
    # Verify that deductions were logged
    log = logger.get_log()
    assert len(log) > 0, "Logger should have recorded at least one deduction"
    
    # Verify that each log entry has the required fields
    for step in log:
        assert step.step_number > 0
        assert 0 <= step.row <= 8
        assert 0 <= step.col <= 8
        assert 1 <= step.value <= 9
        assert step.technique in ["naked_single", "hidden_single_row", 
                                   "hidden_single_column", "hidden_single_box"]


def test_logger_step_numbers_are_sequential():
    """Test that step numbers in log are sequential."""
    # Create a puzzle with multiple empty cells
    grid = Grid()
    
    # Create a simple pattern that will require multiple deductions
    # Fill most cells, leave a few empty
    values = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    
    # Set all values except a few
    empty_cells = [(0, 2), (1, 3), (2, 5)]
    for row in range(9):
        for col in range(9):
            if (row, col) not in empty_cells:
                grid.set_value(row, col, values[row][col])
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Solve the puzzle
    result = engine.solve()
    
    log = logger.get_log()
    
    # Verify step numbers are sequential
    for i, step in enumerate(log):
        assert step.step_number == i + 1, f"Step {i} should have step_number {i+1}, got {step.step_number}"


def test_logger_records_correct_technique():
    """Test that logger records the correct technique for each deduction."""
    grid = Grid()
    
    # Use a valid complete Sudoku and remove one cell to create a naked single
    values = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    
    # Fill all cells except (0, 2) - this will be a naked single
    for row in range(9):
        for col in range(9):
            if not (row == 0 and col == 2):
                grid.set_value(row, col, values[row][col])
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Update candidates and apply naked single
    engine._update_candidates()
    made_progress = engine._apply_naked_single()
    
    assert made_progress, "Should have found a naked single"
    
    log = logger.get_log()
    assert len(log) == 1, "Should have logged exactly one deduction"
    assert log[0].technique == "naked_single", "Technique should be naked_single"
    assert log[0].row == 0
    assert log[0].col == 2
    assert log[0].value == 4


def test_logger_count_matches_deductions():
    """Test that the number of log entries matches the number of deductions made.
    
    Validates: Requirements 3.6 (Log Completeness)
    """
    # Create a puzzle with known number of empty cells
    grid = Grid()
    
    # Fill a complete valid Sudoku grid except for 3 cells
    values = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    
    empty_cells = [(0, 0), (4, 4), (8, 8)]
    cells_to_deduce = len(empty_cells)
    
    for row in range(9):
        for col in range(9):
            if (row, col) not in empty_cells:
                grid.set_value(row, col, values[row][col])
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Solve the puzzle
    result = engine.solve()
    
    log = logger.get_log()
    
    # The number of log entries should equal the number of cells that were deduced
    assert len(log) == cells_to_deduce, \
        f"Expected {cells_to_deduce} log entries, got {len(log)}"


def test_logger_with_partial_solution():
    """Test that logger works correctly even when puzzle is only partially solved."""
    grid = Grid()
    
    # Create a puzzle that cannot be fully solved by logic alone
    # (This is a simplified test - in reality, we'd need a carefully crafted puzzle)
    # For now, just verify that logger works with partial solutions
    
    # Fill some cells
    grid.set_value(0, 0, 5)
    grid.set_value(0, 1, 3)
    grid.set_value(1, 0, 6)
    grid.set_value(1, 1, 7)
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Try to solve
    result = engine.solve()
    
    # Even if the puzzle is only partially solved, the logger should work
    log = logger.get_log()
    
    # Verify that all logged deductions are valid
    for step in log:
        assert step.step_number > 0
        assert 0 <= step.row <= 8
        assert 0 <= step.col <= 8
        assert 1 <= step.value <= 9
        assert step.technique in ["naked_single", "hidden_single_row", 
                                   "hidden_single_column", "hidden_single_box"]


def test_logger_empty_for_already_solved_puzzle():
    """Test that logger has no entries when puzzle is already solved."""
    grid = Grid()
    
    # Fill a complete valid Sudoku grid
    values = [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]
    
    for row in range(9):
        for col in range(9):
            grid.set_value(row, col, values[row][col])
    
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    
    # Solve the already-complete puzzle
    result = engine.solve()
    
    # Logger should have no entries since no deductions were made
    log = logger.get_log()
    assert len(log) == 0, "Logger should be empty for already-solved puzzle"
    assert result.status == SolveStatus.COMPLETE
