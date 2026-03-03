#!/usr/bin/env python3
"""Sudoku Solver - Command Line Interface

Solves 9x9 Sudoku puzzles using logical deduction without guessing.
Reads puzzles from text files and displays the solution.

Usage:
    python sudoku_solver.py <puzzle_file>

Example:
    python sudoku_solver.py puzzles/easy_01.txt
"""
import sys
from src.parser import PuzzleParser
from src.constraint_engine import ConstraintEngine
from src.logger import SolutionLogger
from src.validator import Validator
from src.formatter import OutputFormatter
from src.grid import Grid
from src.result import Err
from src.models import SolveStatus


def display_usage():
    """Display usage instructions when no file path is provided.
    
    Validates: Requirement 7.2
    """
    print("Usage: python sudoku_solver.py <puzzle_file>")
    print()
    print("Solves a 9x9 Sudoku puzzle using logical deduction.")
    print()
    print("The puzzle file should contain:")
    print("  - 9 lines of 9 characters each, OR")
    print("  - A single line of 81 characters")
    print("  - Use digits 1-9 for given values")
    print("  - Use underscore (_) for empty cells")
    print()
    print("Example:")
    print("  python sudoku_solver.py puzzles/easy_01.txt")


def main() -> int:
    """Main entry point for the Sudoku solver CLI.
    
    Validates: Requirements 7.1, 7.2
    
    Returns:
        Exit code: 0 on success, non-zero on error
    """
    # Check if file path argument is provided
    if len(sys.argv) < 2:
        display_usage()
        return 1
    
    file_path = sys.argv[1]
    
    # Parse the puzzle file
    parser = PuzzleParser()
    parse_result = parser.parse_file(file_path)
    
    if isinstance(parse_result, Err):
        print(f"Error: {parse_result.error.message}")
        return 1
    
    grid, given_cells = parse_result.value
    
    # Create a copy of the original grid for validation
    original_grid = Grid()
    for row in range(9):
        for col in range(9):
            value = grid.get_value(row, col)
            if value != 0:
                original_grid.set_value(row, col, value)
    
    # Solve the puzzle
    logger = SolutionLogger()
    engine = ConstraintEngine(grid, logger)
    solve_result = engine.solve()
    
    # Validate the solution if complete
    if solve_result.status == SolveStatus.COMPLETE:
        validator = Validator()
        validation_result = validator.validate_solution(grid, original_grid)
        
        if isinstance(validation_result, Err):
            print(f"Internal error: {validation_result.error.message}")
            return 2
    
    # Format and display the result
    formatter = OutputFormatter()
    output = formatter.format_grid(grid, given_cells)
    print(output)
    
    # Display status message
    if solve_result.status == SolveStatus.PARTIAL:
        print(f"\n{solve_result.message}")
    elif solve_result.status == SolveStatus.COMPLETE:
        print(f"\nSolved! ({solve_result.steps_taken} steps)")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
