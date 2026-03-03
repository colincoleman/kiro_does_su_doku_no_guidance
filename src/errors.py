"""Error types for Sudoku Solver."""
from dataclasses import dataclass
from typing import Optional, Tuple


@dataclass
class ParseError:
    """Error during puzzle parsing."""
    message: str
    line: Optional[int] = None
    column: Optional[int] = None


@dataclass
class ValidationError:
    """Error during solution validation."""
    message: str
    constraint_type: str  # "row", "column", "box", "original_values"
    location: Optional[Tuple[int, int]] = None


@dataclass
class FileError:
    """Error during file operations."""
    message: str
    file_path: str
