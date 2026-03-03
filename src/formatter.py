"""Output formatting for Sudoku puzzles."""
from typing import Set, Tuple
from src.grid import Grid


class OutputFormatter:
    """Formats Sudoku grids for display with visual separators."""
    
    # ANSI escape codes for formatting
    BOLD = '\033[1m'
    RESET = '\033[0m'
    
    def format_grid(self, grid: Grid, given_cells: Set[Tuple[int, int]]) -> str:
        """
        Formats grid with visual separation and distinction between
        given and deduced values.
        
        Args:
            grid: Current puzzle state
            given_cells: Set of (row, col) tuples for originally given values
            
        Returns:
            Formatted string representation with box separators.
            Given values are displayed in bold, deduced values in normal text.
        """
        lines = []
        
        for row in range(9):
            row_parts = []
            
            for col in range(9):
                value = grid.get_value(row, col)
                
                # Use underscore for empty cells, digit for filled cells
                if value == 0:
                    row_parts.append('_')
                else:
                    # Apply bold formatting to given values
                    if (row, col) in given_cells:
                        row_parts.append(f'{self.BOLD}{value}{self.RESET}')
                    else:
                        row_parts.append(str(value))
                
                # Add vertical separator after columns 2 and 5 (between 3x3 boxes)
                if col in [2, 5]:
                    row_parts.append(' | ')
                elif col < 8:
                    row_parts.append(' ')
            
            lines.append(''.join(row_parts))
            
            # Add horizontal separator after rows 2 and 5 (between 3x3 boxes)
            if row in [2, 5]:
                lines.append('------+-------+------')
        
        return '\n'.join(lines)
