"""Unit tests for OutputFormatter."""
import pytest
from src.formatter import OutputFormatter
from src.grid import Grid


def test_format_empty_grid():
    """Test formatting an empty grid shows all underscores."""
    grid = Grid()
    formatter = OutputFormatter()
    given_cells = set()
    
    output = formatter.format_grid(grid, given_cells)
    
    # Should have 9 rows plus 2 separator rows
    lines = output.split('\n')
    assert len(lines) == 11
    
    # Check first row format (no ANSI codes for empty cells)
    assert lines[0] == '_ _ _ | _ _ _ | _ _ _'
    
    # Check separator after row 3
    assert lines[3] == '------+-------+------'
    
    # Check separator after row 6
    assert lines[7] == '------+-------+------'


def test_format_partial_grid():
    """Test formatting a partially filled grid."""
    grid = Grid()
    formatter = OutputFormatter()
    
    # Fill some cells
    grid.set_value(0, 0, 5)
    grid.set_value(0, 1, 3)
    grid.set_value(0, 4, 7)
    grid.set_value(1, 0, 6)
    grid.set_value(2, 0, 1)
    
    given_cells = {(0, 0), (0, 1), (0, 4), (1, 0), (2, 0)}
    
    output = formatter.format_grid(grid, given_cells)
    lines = output.split('\n')
    
    # Check first row has the values with bold formatting for given cells
    # Given cells should have ANSI codes
    assert f'{formatter.BOLD}5{formatter.RESET}' in lines[0]
    assert f'{formatter.BOLD}3{formatter.RESET}' in lines[0]
    assert f'{formatter.BOLD}7{formatter.RESET}' in lines[0]


def test_format_complete_grid():
    """Test formatting a completely filled grid."""
    grid = Grid()
    formatter = OutputFormatter()
    
    # Fill a complete valid row
    for col in range(9):
        grid.set_value(0, col, col + 1)
    
    given_cells = set()
    
    output = formatter.format_grid(grid, given_cells)
    lines = output.split('\n')
    
    # Check first row (no bold formatting since no given cells)
    assert '1 2 3 | 4 5 6 | 7 8 9' == lines[0]


def test_format_has_correct_structure():
    """Test that output has correct number of rows and separators."""
    grid = Grid()
    formatter = OutputFormatter()
    given_cells = set()
    
    output = formatter.format_grid(grid, given_cells)
    lines = output.split('\n')
    
    # Should have 11 lines total (9 data rows + 2 separators)
    assert len(lines) == 11
    
    # Separators should be at indices 3 and 7
    assert lines[3] == '------+-------+------'
    assert lines[7] == '------+-------+------'
    
    # All other lines should contain pipe separators
    for i in [0, 1, 2, 4, 5, 6, 8, 9, 10]:
        assert '|' in lines[i]


def test_format_box_separators():
    """Test that 3x3 box separators are correctly placed."""
    grid = Grid()
    formatter = OutputFormatter()
    given_cells = set()
    
    output = formatter.format_grid(grid, given_cells)
    lines = output.split('\n')
    
    # Each data row should have exactly 2 vertical separators (|)
    for i in [0, 1, 2, 4, 5, 6, 8, 9, 10]:
        assert lines[i].count('|') == 2
    
    # Horizontal separators should have exactly 2 plus signs
    assert lines[3].count('+') == 2
    assert lines[7].count('+') == 2


def test_format_distinguishes_given_vs_deduced():
    """Test that given values are visually distinct from deduced values."""
    grid = Grid()
    formatter = OutputFormatter()
    
    # Set some values
    grid.set_value(0, 0, 5)  # Given
    grid.set_value(0, 1, 3)  # Deduced
    grid.set_value(0, 2, 4)  # Given
    
    given_cells = {(0, 0), (0, 2)}
    
    output = formatter.format_grid(grid, given_cells)
    lines = output.split('\n')
    
    # Given values should have bold formatting
    assert f'{formatter.BOLD}5{formatter.RESET}' in lines[0]
    assert f'{formatter.BOLD}4{formatter.RESET}' in lines[0]
    
    # Deduced value should not have bold formatting
    # Check that '3' appears without ANSI codes around it
    assert ' 3 ' in lines[0]
    assert f'{formatter.BOLD}3{formatter.RESET}' not in lines[0]
