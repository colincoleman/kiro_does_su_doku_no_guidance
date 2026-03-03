# Requirements Document

## Introduction

The Sudoku Solver is a Python program that solves 9x9 Sudoku puzzles using logical deduction without guessing. The program reads puzzles from text files, applies constraint propagation and logical solving techniques, and logs each deduction step for potential animation purposes.

## Glossary

- **Sudoku_Solver**: The main system that coordinates puzzle loading, solving, and output
- **Puzzle_Parser**: Component that reads and validates puzzle input from text files
- **Constraint_Engine**: Component that applies Sudoku rules to deduce cell values
- **Solution_Logger**: Component that records each deduction step during solving
- **Cell**: A single position in the 9x9 grid, identified by row and column (0-8)
- **Candidate**: A possible value (1-9) for an unfilled cell
- **Deduction**: The logical determination of a cell's value based on Sudoku constraints
- **Valid_Puzzle**: A puzzle configuration that follows Sudoku rules (no duplicates in rows, columns, or 3x3 boxes)

## Requirements

### Requirement 1: Parse Puzzle Input

**User Story:** As a user, I want to load Sudoku puzzles from text files, so that I can solve puzzles stored in a simple format.

#### Acceptance Criteria

1. WHEN a text file path is provided, THE Puzzle_Parser SHALL read the file contents
2. THE Puzzle_Parser SHALL accept input as 9 rows of 9 characters each, where characters are digits 1-9 or underscore
3. THE Puzzle_Parser SHALL accept input as a single string of 81 characters, where characters are digits 1-9 or underscore
4. WHEN the input contains invalid characters, THE Puzzle_Parser SHALL return an error message identifying the invalid character
5. WHEN the input does not contain exactly 81 characters, THE Puzzle_Parser SHALL return an error message with the actual character count
6. WHEN the input violates Sudoku rules, THE Puzzle_Parser SHALL return an error message identifying the constraint violation
7. WHEN valid input is provided, THE Puzzle_Parser SHALL create a 9x9 grid representation with given values and empty cells

### Requirement 2: Apply Logical Deduction

**User Story:** As a user, I want the solver to use only logical deduction, so that the solution demonstrates reasoning rather than trial-and-error.

#### Acceptance Criteria

1. THE Constraint_Engine SHALL identify candidates for each empty cell based on row, column, and 3x3 box constraints
2. WHEN a cell has exactly one candidate, THE Constraint_Engine SHALL deduce that cell's value
3. WHEN a candidate appears in only one cell within a row, THE Constraint_Engine SHALL deduce that cell's value
4. WHEN a candidate appears in only one cell within a column, THE Constraint_Engine SHALL deduce that cell's value
5. WHEN a candidate appears in only one cell within a 3x3 box, THE Constraint_Engine SHALL deduce that cell's value
6. THE Constraint_Engine SHALL propagate each deduction to update candidates in related cells
7. THE Constraint_Engine SHALL NOT use guessing, backtracking, or trial-and-error techniques

### Requirement 3: Log Solution Steps

**User Story:** As a developer, I want each deduction logged with details, so that I can create an animation of the solving process in the future.

#### Acceptance Criteria

1. WHEN a cell value is deduced, THE Solution_Logger SHALL record the cell position (row and column)
2. WHEN a cell value is deduced, THE Solution_Logger SHALL record the deduced value
3. WHEN a cell value is deduced, THE Solution_Logger SHALL record the deduction technique used
4. WHEN a cell value is deduced, THE Solution_Logger SHALL record the step number in sequence
5. THE Solution_Logger SHALL maintain logs in chronological order
6. THE Solution_Logger SHALL provide access to the complete log after solving completes

### Requirement 4: Handle Unsolvable Puzzles

**User Story:** As a user, I want clear feedback when a puzzle cannot be solved by logic alone, so that I understand the solver's limitations.

#### Acceptance Criteria

1. WHEN no deductions can be made and empty cells remain, THE Sudoku_Solver SHALL report the puzzle as unsolvable by logical deduction
2. WHEN reporting an unsolvable puzzle, THE Sudoku_Solver SHALL indicate the number of cells that were filled
3. WHEN reporting an unsolvable puzzle, THE Sudoku_Solver SHALL indicate the number of cells that remain empty
4. THE Sudoku_Solver SHALL provide the partial solution state when logical deduction is exhausted

### Requirement 5: Output Solution

**User Story:** As a user, I want to see the solved puzzle, so that I can verify the solution is correct.

#### Acceptance Criteria

1. WHEN the puzzle is completely solved, THE Sudoku_Solver SHALL display the filled 9x9 grid
2. THE Sudoku_Solver SHALL format output as 9 rows of 9 digits with clear visual separation
3. THE Sudoku_Solver SHALL distinguish between originally given values and deduced values in the output
4. WHEN the puzzle is partially solved, THE Sudoku_Solver SHALL display the current state with remaining empty cells marked

### Requirement 6: Validate Solution Correctness

**User Story:** As a user, I want confidence that the solution is correct, so that I can trust the solver's output.

#### Acceptance Criteria

1. WHEN solving completes, THE Sudoku_Solver SHALL verify each row contains digits 1-9 exactly once
2. WHEN solving completes, THE Sudoku_Solver SHALL verify each column contains digits 1-9 exactly once
3. WHEN solving completes, THE Sudoku_Solver SHALL verify each 3x3 box contains digits 1-9 exactly once
4. WHEN solving completes, THE Sudoku_Solver SHALL verify all originally given values remain unchanged
5. IF validation fails, THEN THE Sudoku_Solver SHALL report an internal error with details of the validation failure

### Requirement 7: Command Line Interface

**User Story:** As a user, I want to run the solver from the command line with a file path, so that I can easily solve puzzles without modifying code.

#### Acceptance Criteria

1. THE Sudoku_Solver SHALL accept a file path as a command line argument
2. WHEN no file path is provided, THE Sudoku_Solver SHALL display usage instructions
3. WHEN the specified file does not exist, THE Sudoku_Solver SHALL display an error message with the file path
4. THE Sudoku_Solver SHALL display the solution or error message to standard output
5. WHEN solving succeeds, THE Sudoku_Solver SHALL exit with status code 0
6. WHEN an error occurs, THE Sudoku_Solver SHALL exit with a non-zero status code
