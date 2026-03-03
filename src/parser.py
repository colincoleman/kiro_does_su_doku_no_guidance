"""Puzzle parser for reading and validating Sudoku puzzles from text files."""
from typing import Set, Tuple
from src.grid import Grid
from src.errors import ParseError, FileError
from src.result import Result, Ok, Err


class PuzzleParser:
    """Parses Sudoku puzzles from text files."""
    
    def parse_file(self, file_path: str) -> Result[Tuple[Grid, Set[Tuple[int, int]]], ParseError | FileError]:
        """
        Reads puzzle from file and creates grid representation.
        
        Args:
            file_path: Path to text file containing puzzle
            
        Returns:
            Result containing (Grid, given_cells) on success or error on failure
            given_cells is a set of (row, col) tuples for originally given values
        """
        # Read file contents
        try:
            with open(file_path, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            return Err(FileError(
                message=f"File not found: {file_path}",
                file_path=file_path
            ))
        except IOError as e:
            return Err(FileError(
                message=f"Error reading file: {str(e)}",
                file_path=file_path
            ))
        
        # Parse the content
        return self._parse_content(content)
    
    def _parse_content(self, content: str) -> Result[Tuple[Grid, Set[Tuple[int, int]]], ParseError]:
        """
        Parses puzzle content from string.
        
        Supports two formats:
        - 9 lines of 9 characters each (digits 1-9 or underscore)
        - Single line of 81 characters (digits 1-9 or underscore)
        
        Args:
            content: String containing puzzle data
            
        Returns:
            Result containing (Grid, given_cells) on success or ParseError on failure
        """
        # Remove leading/trailing whitespace
        content = content.strip()
        
        # Determine format and extract characters
        lines = content.split('\n')
        
        if len(lines) == 1:
            # Single line format (81 characters)
            chars = content
        else:
            # Multi-line format (9 lines of 9 characters)
            chars = ''.join(lines)
        
        # Validate format
        validation_result = self._validate_format(chars)
        if isinstance(validation_result, Err):
            return validation_result
        
        # Create grid from validated characters
        grid = Grid()
        given_cells: Set[Tuple[int, int]] = set()
        
        for i, char in enumerate(chars):
            row = i // 9
            col = i % 9
            
            if char != '_':
                value = int(char)
                grid.set_value(row, col, value)
                given_cells.add((row, col))
        
        # Validate Sudoku rules
        validation_result = self._validate_sudoku_rules(grid)
        if isinstance(validation_result, Err):
            return validation_result
        
        return Ok((grid, given_cells))
    
    def _validate_format(self, chars: str) -> Result[None, ParseError]:
        """
        Validates character count and allowed characters.
        
        Args:
            chars: String of puzzle characters
            
        Returns:
            Result with None on success or ParseError on failure
        """
        # Check character count
        if len(chars) != 81:
            return Err(ParseError(
                message=f"Invalid puzzle length: expected 81 characters, got {len(chars)}"
            ))
        
        # Check for invalid characters
        valid_chars = set('123456789_')
        for i, char in enumerate(chars):
            if char not in valid_chars:
                row = i // 9
                col = i % 9
                return Err(ParseError(
                    message=f"Invalid character '{char}' at position ({row}, {col})",
                    line=row,
                    column=col
                ))
        
        return Ok(None)
    
    def _validate_sudoku_rules(self, grid: Grid) -> Result[None, ParseError]:
        """
        Validates no duplicates in rows, columns, boxes.
        
        Args:
            grid: Grid to validate
            
        Returns:
            Result with None on success or ParseError on failure
        """
        # Check rows
        for row in range(9):
            values = grid.get_row_values(row)
            if len(values) != len(set(values)):
                return Err(ParseError(
                    message=f"Duplicate value in row {row}"
                ))
        
        # Check columns
        for col in range(9):
            values = grid.get_col_values(col)
            if len(values) != len(set(values)):
                return Err(ParseError(
                    message=f"Duplicate value in column {col}"
                ))
        
        # Check 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                values = grid.get_box_values(box_row, box_col)
                if len(values) != len(set(values)):
                    return Err(ParseError(
                        message=f"Duplicate value in box ({box_row}, {box_col})"
                    ))
        
        return Ok(None)
