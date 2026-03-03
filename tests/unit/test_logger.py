"""Unit tests for SolutionLogger."""
import pytest
from src.logger import SolutionLogger
from src.models import DeductionStep


def test_logger_initialization():
    """Test that logger initializes with empty log."""
    logger = SolutionLogger()
    assert logger.get_log() == []


def test_log_single_deduction():
    """Test logging a single deduction step."""
    logger = SolutionLogger()
    
    logger.log_deduction(row=0, col=0, value=5, technique="naked_single")
    
    log = logger.get_log()
    assert len(log) == 1
    assert log[0].step_number == 1
    assert log[0].row == 0
    assert log[0].col == 0
    assert log[0].value == 5
    assert log[0].technique == "naked_single"


def test_log_multiple_deductions():
    """Test logging multiple deduction steps."""
    logger = SolutionLogger()
    
    logger.log_deduction(row=0, col=0, value=5, technique="naked_single")
    logger.log_deduction(row=1, col=2, value=3, technique="hidden_single_row")
    logger.log_deduction(row=4, col=7, value=9, technique="hidden_single_box")
    
    log = logger.get_log()
    assert len(log) == 3
    
    # Verify step numbers are sequential
    assert log[0].step_number == 1
    assert log[1].step_number == 2
    assert log[2].step_number == 3
    
    # Verify second deduction details
    assert log[1].row == 1
    assert log[1].col == 2
    assert log[1].value == 3
    assert log[1].technique == "hidden_single_row"
    
    # Verify third deduction details
    assert log[2].row == 4
    assert log[2].col == 7
    assert log[2].value == 9
    assert log[2].technique == "hidden_single_box"


def test_log_chronological_order():
    """Test that log maintains chronological order."""
    logger = SolutionLogger()
    
    # Log deductions in sequence
    for i in range(10):
        logger.log_deduction(row=i, col=i, value=i+1, technique="naked_single")
    
    log = logger.get_log()
    
    # Verify step numbers are monotonically increasing
    for i in range(len(log)):
        assert log[i].step_number == i + 1


def test_get_log_returns_copy():
    """Test that get_log returns a copy, not the original list."""
    logger = SolutionLogger()
    
    logger.log_deduction(row=0, col=0, value=5, technique="naked_single")
    
    log1 = logger.get_log()
    log2 = logger.get_log()
    
    # Verify they are equal but not the same object
    assert log1 == log2
    assert log1 is not log2


def test_log_all_required_metadata():
    """Test that all required metadata is stored in DeductionStep.
    
    Validates: Requirements 3.1, 3.2, 3.3, 3.4
    """
    logger = SolutionLogger()
    
    logger.log_deduction(row=5, col=7, value=8, technique="hidden_single_column")
    
    log = logger.get_log()
    step = log[0]
    
    # Verify all required fields are present
    assert hasattr(step, 'step_number')
    assert hasattr(step, 'row')
    assert hasattr(step, 'col')
    assert hasattr(step, 'value')
    assert hasattr(step, 'technique')
    
    # Verify values are correct
    assert step.step_number == 1  # Requirement 3.4: step number in sequence
    assert step.row == 5  # Requirement 3.1: cell position (row)
    assert step.col == 7  # Requirement 3.1: cell position (column)
    assert step.value == 8  # Requirement 3.2: deduced value
    assert step.technique == "hidden_single_column"  # Requirement 3.3: technique used


def test_log_maintains_chronological_order():
    """Test that logger maintains logs in chronological order.
    
    Validates: Requirements 3.5
    """
    logger = SolutionLogger()
    
    # Log multiple deductions
    logger.log_deduction(row=0, col=0, value=1, technique="naked_single")
    logger.log_deduction(row=1, col=1, value=2, technique="hidden_single_row")
    logger.log_deduction(row=2, col=2, value=3, technique="hidden_single_box")
    
    log = logger.get_log()
    
    # Verify chronological order by checking step numbers
    for i in range(len(log) - 1):
        assert log[i].step_number < log[i + 1].step_number


def test_get_log_provides_complete_access():
    """Test that get_log provides access to complete log after solving.
    
    Validates: Requirements 3.6
    """
    logger = SolutionLogger()
    
    # Simulate a solving process with multiple deductions
    deductions = [
        (0, 0, 5, "naked_single"),
        (0, 1, 3, "hidden_single_row"),
        (1, 0, 6, "hidden_single_column"),
        (2, 2, 9, "hidden_single_box"),
    ]
    
    for row, col, value, technique in deductions:
        logger.log_deduction(row, col, value, technique)
    
    # Get complete log
    log = logger.get_log()
    
    # Verify all deductions are present
    assert len(log) == len(deductions)
    
    # Verify each deduction is recorded correctly
    for i, (row, col, value, technique) in enumerate(deductions):
        assert log[i].row == row
        assert log[i].col == col
        assert log[i].value == value
        assert log[i].technique == technique
