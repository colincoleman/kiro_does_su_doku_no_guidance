# Design Document: Sudoku Solver

## Overview

The Sudoku Solver is a Python application that solves 9x9 Sudoku puzzles using pure logical deduction without guessing or backtracking. The system reads puzzles from text files, applies constraint propagation and logical solving techniques, logs each deduction step, and outputs the solution with clear visual formatting.

The solver is designed with three core principles:
1. **Logic-only solving**: No trial-and-error or backtracking
2. **Transparency**: Every deduction is logged with technique and reasoning
3. **Simplicity**: Clean command-line interface with clear error messages

The architecture separates concerns into distinct components: puzzle parsing and validation, constraint-based solving logic, solution logging, and output formatting. This separation enables future extensions such as animation of the solving process or alternative solving strategies.

## Architecture

The system follows a pipeline architecture with four main components:

```mermaid
graph LR
    A[Text File] --> B[Puzzle Parser]
    B --> C[Constraint Engine]
    C --> D[Solution Logger]
    D --> E[Output Formatter]
    E --> F[Console Output]
    
    C -.logs to.-> D
    C -.validates with.-> G[Validator]
```

**Component Responsibilities:**

- **Puzzle Parser**: Reads text files, validates format and Sudoku rules, creates internal grid representation
- **Constraint Engine**: Applies logical deduction techniques, propagates constraints, determines cell values
- **Solution Logger**: Records each deduction step with metadata for potential animation
- **Output Formatter**: Displays solved/partial puzzles with visual distinction between given and deduced values
- **Validator**: Verifies solution correctness against Sudoku rules

**Data Flow:**
1. User provides file path via command line
2. Parser reads and validates input, creates grid
3. Constraint Engine iteratively applies deduction techniques
4. Each deduction is logged by Solution Logger
5. Validator checks final solution correctness
6. Output Formatter displays result to console

## Components and Interfaces

### Puzzle Parser

**Purpose**: Read and validate puzzle input from text files

**Interface**:
```python
class PuzzleParser:
    def parse_file(self, file_path: str) -> Result[Grid, ParseError]:
        """
        Reads puzzle from file and creates grid representation.
        
        Args:
            file_path: Path to text file containing puzzle
            
        Returns:
            Result containing Grid on success or ParseError on failure
        """
        pass
    
    def _validate_format(self, content: str) -> Result[List[str], ParseError]:
        """Validates character count and allowed characters"""
        pass
    
    def _validate_sudoku_rules(self, grid: Grid) -> Result[None, ParseError]:
        """Validates no duplicates in rows, columns, boxes"""
        pass
```

**Input Formats Supported**:
- 9 lines of 9 characters each (digits 1-9 or underscore)
- Single line of 81 characters (digits 1-9 or underscore)

**Error Handling**:
- Invalid characters: Report character and position
- Wrong character count: Report expected vs actual
- Rule violations: Report constraint type and location

### Constraint Engine

**Purpose**: Apply logical deduction techniques to solve puzzle

**Interface**:
```python
class ConstraintEngine:
    def __init__(self, grid: Grid, logger: SolutionLogger):
        """Initialize with puzzle grid and logger"""
        pass
    
    def solve(self) -> SolveResult:
        """
        Applies deduction techniques until solved or stuck.
        
        Returns:
            SolveResult indicating success, partial solution, or error
        """
        pass
    
    def _update_candidates(self) -> None:
        """Updates candidate sets for all empty cells"""
        pass
    
    def _apply_naked_single(self) -> bool:
        """Finds cells with exactly one candidate"""
        pass
    
    def _apply_hidden_single(self) -> bool:
        """Finds candidates appearing once in row/col/box"""
        pass
    
    def _propagate_deduction(self, row: int, col: int, value: int) -> None:
        """Updates candidates after deducing a cell value"""
        pass
```

**Deduction Techniques**:
1. **Naked Single**: Cell has only one candidate remaining
2. **Hidden Single (Row)**: Candidate appears in only one cell in row
3. **Hidden Single (Column)**: Candidate appears in only one cell in column
4. **Hidden Single (Box)**: Candidate appears in only one cell in 3x3 box

**Solving Loop**:
```
while puzzle not complete:
    made_progress = False
    
    for each technique:
        if technique finds deduction:
            apply deduction
            log step
            propagate constraints
            made_progress = True
    
    if not made_progress:
        return partial solution (unsolvable by logic)
    
return complete solution
```

### Solution Logger

**Purpose**: Record each deduction step for potential animation

**Interface**:
```python
class SolutionLogger:
    def log_deduction(
        self,
        step: int,
        row: int,
        col: int,
        value: int,
        technique: str
    ) -> None:
        """Records a single deduction step"""
        pass
    
    def get_log(self) -> List[DeductionStep]:
        """Returns complete log in chronological order"""
        pass
```

**DeductionStep Structure**:
```python
@dataclass
class DeductionStep:
    step_number: int
    row: int  # 0-8
    col: int  # 0-8
    value: int  # 1-9
    technique: str  # "naked_single", "hidden_single_row", etc.
```

### Output Formatter

**Purpose**: Display puzzle state with clear visual formatting

**Interface**:
```python
class OutputFormatter:
    def format_grid(self, grid: Grid, given_cells: Set[Tuple[int, int]]) -> str:
        """
        Formats grid with visual separation and distinction between
        given and deduced values.
        
        Args:
            grid: Current puzzle state
            given_cells: Set of (row, col) tuples for originally given values
            
        Returns:
            Formatted string representation
        """
        pass
```

**Output Format**:
```
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

Given values displayed in bold or with different marker in actual implementation.

### Validator

**Purpose**: Verify solution correctness

**Interface**:
```python
class Validator:
    def validate_solution(self, grid: Grid, original_grid: Grid) -> Result[None, ValidationError]:
        """
        Verifies solution satisfies all Sudoku constraints and preserves
        original values.
        
        Returns:
            Result with None on success or ValidationError on failure
        """
        pass
    
    def _check_rows(self, grid: Grid) -> bool:
        """Verifies each row contains 1-9 exactly once"""
        pass
    
    def _check_columns(self, grid: Grid) -> bool:
        """Verifies each column contains 1-9 exactly once"""
        pass
    
    def _check_boxes(self, grid: Grid) -> bool:
        """Verifies each 3x3 box contains 1-9 exactly once"""
        pass
    
    def _check_original_values(self, grid: Grid, original: Grid) -> bool:
        """Verifies given values remain unchanged"""
        pass
```

## Data Models

### Grid

```python
class Grid:
    """Represents a 9x9 Sudoku grid"""
    
    def __init__(self):
        # 9x9 array, 0 represents empty cell, 1-9 are values
        self.cells: List[List[int]] = [[0] * 9 for _ in range(9)]
        
        # Candidate sets for each cell (empty for filled cells)
        self.candidates: List[List[Set[int]]] = [
            [set(range(1, 10)) for _ in range(9)] for _ in range(9)
        ]
    
    def get_value(self, row: int, col: int) -> int:
        """Returns value at position (0 if empty)"""
        pass
    
    def set_value(self, row: int, col: int, value: int) -> None:
        """Sets value and clears candidates for that cell"""
        pass
    
    def get_candidates(self, row: int, col: int) -> Set[int]:
        """Returns candidate set for cell"""
        pass
    
    def remove_candidate(self, row: int, col: int, value: int) -> None:
        """Removes value from cell's candidate set"""
        pass
    
    def is_complete(self) -> bool:
        """Returns True if all cells are filled"""
        pass
    
    def count_filled(self) -> int:
        """Returns number of filled cells"""
        pass
    
    def get_row_values(self, row: int) -> List[int]:
        """Returns all non-zero values in row"""
        pass
    
    def get_col_values(self, col: int) -> List[int]:
        """Returns all non-zero values in column"""
        pass
    
    def get_box_values(self, box_row: int, box_col: int) -> List[int]:
        """Returns all non-zero values in 3x3 box"""
        pass
```

### Result Types

```python
from typing import Generic, TypeVar, Union
from dataclasses import dataclass

T = TypeVar('T')
E = TypeVar('E')

@dataclass
class Ok(Generic[T]):
    value: T

@dataclass
class Err(Generic[E]):
    error: E

Result = Union[Ok[T], Err[E]]
```

### Error Types

```python
@dataclass
class ParseError:
    message: str
    line: Optional[int] = None
    column: Optional[int] = None

@dataclass
class ValidationError:
    message: str
    constraint_type: str  # "row", "column", "box", "original_values"
    location: Optional[Tuple[int, int]] = None

@dataclass
class FileError:
    message: str
    file_path: str
```

### Solve Result

```python
from enum import Enum

class SolveStatus(Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    ERROR = "error"

@dataclass
class SolveResult:
    status: SolveStatus
    grid: Grid
    steps_taken: int
    cells_filled: int
    cells_remaining: int
    message: str
```

## Correctness Properties


*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Valid Input Parsing

*For any* valid Sudoku input (either 9 rows of 9 characters or 81-character string with digits 1-9 or underscore), parsing should successfully create a 9x9 grid representation where each given value matches the input and empty cells are marked.

**Validates: Requirements 1.2, 1.3, 1.7**

### Property 2: Invalid Character Rejection

*For any* input string containing characters other than digits 1-9 or underscore, the parser should return an error identifying the invalid character.

**Validates: Requirements 1.4**

### Property 3: Length Validation

*For any* input string with length not equal to 81 characters (accounting for newlines in multi-line format), the parser should return an error with the actual character count.

**Validates: Requirements 1.5**

### Property 4: Sudoku Rule Validation

*For any* input grid that violates Sudoku constraints (duplicate values in any row, column, or 3x3 box), the parser should return an error identifying the constraint violation.

**Validates: Requirements 1.6**

### Property 5: Candidate Calculation Correctness

*For any* puzzle state and empty cell, the calculated candidate set should contain exactly those values (1-9) that do not appear in the cell's row, column, or 3x3 box.

**Validates: Requirements 2.1**

### Property 6: Naked Single Deduction

*For any* puzzle state where an empty cell has exactly one candidate, the constraint engine should deduce that cell's value to be that candidate.

**Validates: Requirements 2.2**

### Property 7: Hidden Single Deduction

*For any* puzzle state where a candidate value appears in only one cell within a row, column, or 3x3 box, the constraint engine should deduce that cell's value to be that candidate.

**Validates: Requirements 2.3, 2.4, 2.5**

### Property 8: Constraint Propagation

*For any* deduction made at position (row, col) with value v, all cells in the same row, column, and 3x3 box should have v removed from their candidate sets.

**Validates: Requirements 2.6**

### Property 9: Deduction Logging Completeness

*For any* deduction made during solving, the solution log should contain an entry with the cell position (row, column), deduced value, technique used, and sequential step number.

**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

### Property 10: Log Chronological Order

*For any* solution log, the step numbers should be monotonically increasing (each step number is greater than the previous).

**Validates: Requirements 3.5**

### Property 11: Log Completeness

*For any* solved or partially solved puzzle, the number of entries in the solution log should equal the number of cells that were deduced (not originally given).

**Validates: Requirements 3.6**

### Property 12: Unsolvable Puzzle Reporting

*For any* puzzle that reaches a state where no deductions can be made and empty cells remain, the solver should report it as unsolvable and include the number of filled cells, number of empty cells, and the current partial grid state.

**Validates: Requirements 4.1, 4.2, 4.3, 4.4**

### Property 13: Output Format Structure

*For any* puzzle state (complete or partial), the formatted output should contain exactly 9 rows with 9 values each, with visual separators between 3x3 boxes, and empty cells marked with a placeholder character.

**Validates: Requirements 5.1, 5.2, 5.4**

### Property 14: Given vs Deduced Distinction

*For any* solved puzzle output, given values and deduced values should be visually distinguishable in the formatted output.

**Validates: Requirements 5.3**

### Property 15: Solution Validation

*For any* completed puzzle, each row, column, and 3x3 box should contain the digits 1-9 exactly once, and all originally given values should remain unchanged.

**Validates: Requirements 6.1, 6.2, 6.3, 6.4**

### Property 16: Validation Failure Reporting

*For any* solution that fails validation, an internal error should be reported with details identifying which constraint was violated (row, column, box, or original values).

**Validates: Requirements 6.5**

### Property 17: File Error Handling

*For any* non-existent file path provided as input, the solver should display an error message containing the file path and exit with a non-zero status code.

**Validates: Requirements 7.3, 7.6**

### Property 18: Output Destination

*For any* execution of the solver (success or error), all output messages should be written to standard output.

**Validates: Requirements 7.4**

### Property 19: Exit Code Correctness

*For any* execution, the exit status code should be 0 if solving succeeds and non-zero if any error occurs (parse error, file error, validation error).

**Validates: Requirements 7.5, 7.6**

## Error Handling

The system uses a Result type pattern to handle errors explicitly without exceptions for expected failure cases:

**Error Categories:**

1. **Parse Errors**: Invalid format, wrong character count, invalid characters, rule violations
   - Return `Err(ParseError)` with descriptive message
   - Include line/column information when applicable

2. **File Errors**: File not found, permission denied, read errors
   - Return `Err(FileError)` with file path
   - Display user-friendly message to console

3. **Validation Errors**: Solution violates Sudoku constraints
   - Return `Err(ValidationError)` with constraint type and location
   - Treated as internal error (should not occur with correct logic)

4. **Unsolvable Puzzles**: Not an error, but a valid outcome
   - Return `Ok(SolveResult)` with status=PARTIAL
   - Include partial solution and cell counts

**Error Propagation:**

```python
def main(file_path: str) -> int:
    # Parse puzzle
    parse_result = parser.parse_file(file_path)
    if isinstance(parse_result, Err):
        print(f"Parse error: {parse_result.error.message}")
        return 1
    
    grid = parse_result.value
    
    # Solve puzzle
    solve_result = engine.solve()
    
    if solve_result.status == SolveStatus.ERROR:
        print(f"Error: {solve_result.message}")
        return 2
    
    # Validate solution
    if solve_result.status == SolveStatus.COMPLETE:
        validation_result = validator.validate_solution(grid, original_grid)
        if isinstance(validation_result, Err):
            print(f"Internal error: {validation_result.error.message}")
            return 3
    
    # Display result
    print(formatter.format_grid(grid, given_cells))
    
    if solve_result.status == SolveStatus.PARTIAL:
        print(f"\nUnsolvable by logic: {solve_result.cells_filled} filled, "
              f"{solve_result.cells_remaining} remaining")
    
    return 0
```

**Error Messages:**

All error messages should be:
- Clear and actionable
- Include relevant context (file path, position, constraint type)
- Avoid technical jargon when addressing user errors
- Include technical details for internal errors

## Testing Strategy

The Sudoku Solver will use a dual testing approach combining unit tests and property-based tests to ensure comprehensive correctness.

### Property-Based Testing

Property-based testing will be implemented using **Hypothesis** for Python. Each correctness property from the design will be implemented as a property test that verifies the behavior holds across randomly generated inputs.

**Configuration:**
- Minimum 100 iterations per property test
- Each test tagged with comment: `# Feature: sudoku-solver, Property {number}: {property_text}`
- Custom generators for valid Sudoku grids, partial puzzles, and invalid inputs

**Key Property Tests:**

1. **Parsing Properties** (Properties 1-4):
   - Generate random valid/invalid puzzle strings
   - Verify parsing behavior and error messages
   - Test both input formats (9x9 and 81-char)

2. **Solving Properties** (Properties 5-8):
   - Generate random puzzle states with known patterns
   - Verify candidate calculation, deduction techniques, and propagation
   - Use puzzles with specific characteristics (naked singles, hidden singles)

3. **Logging Properties** (Properties 9-11):
   - Generate random solvable puzzles
   - Verify log completeness, ordering, and content
   - Check log entries match actual deductions

4. **Validation Properties** (Properties 15-16):
   - Generate random completed grids (valid and invalid)
   - Verify validation correctly identifies constraint violations
   - Test preservation of original values

5. **Output Properties** (Properties 13-14, 18):
   - Generate random puzzle states
   - Verify output format structure and content
   - Check visual distinction between given and deduced values

**Example Property Test:**

```python
from hypothesis import given, strategies as st

# Feature: sudoku-solver, Property 5: Candidate Calculation Correctness
@given(st.builds(generate_partial_puzzle))
def test_candidate_calculation(puzzle_state):
    """For any puzzle state and empty cell, candidates should be 
    values not in row, col, or box"""
    grid = Grid.from_state(puzzle_state)
    engine = ConstraintEngine(grid, SolutionLogger())
    engine._update_candidates()
    
    for row in range(9):
        for col in range(9):
            if grid.get_value(row, col) == 0:
                candidates = grid.get_candidates(row, col)
                row_vals = set(grid.get_row_values(row))
                col_vals = set(grid.get_col_values(col))
                box_vals = set(grid.get_box_values(row // 3, col // 3))
                
                forbidden = row_vals | col_vals | box_vals
                expected = set(range(1, 10)) - forbidden
                
                assert candidates == expected
```

### Unit Testing

Unit tests will focus on specific examples, edge cases, and integration points that complement property-based tests.

**Unit Test Focus Areas:**

1. **Specific Examples**:
   - Known Sudoku puzzles with verified solutions
   - Edge cases: minimal clue puzzles, puzzles with unique patterns
   - Example from requirements (no file path provided, file not found)

2. **Component Integration**:
   - Parser → Engine → Logger → Formatter pipeline
   - Error propagation through components
   - CLI argument handling

3. **Edge Cases**:
   - Empty puzzle (all underscores)
   - Already solved puzzle
   - Puzzle with single empty cell
   - Puzzle requiring all deduction techniques

4. **Error Conditions**:
   - Various invalid input formats
   - File I/O errors
   - Validation failures (simulated)

**Example Unit Tests:**

```python
def test_no_file_path_shows_usage():
    """Feature: sudoku-solver, Requirement 7.2"""
    result = subprocess.run(['python', 'sudoku_solver.py'], 
                          capture_output=True, text=True)
    assert 'usage' in result.stdout.lower()
    assert result.returncode != 0

def test_known_easy_puzzle():
    """Feature: sudoku-solver, Integration test with known solution"""
    puzzle = load_test_puzzle('easy_01.txt')
    expected = load_test_solution('easy_01_solution.txt')
    
    result = solver.solve(puzzle)
    
    assert result.status == SolveStatus.COMPLETE
    assert result.grid == expected
    assert len(result.log) > 0

def test_minimal_clue_puzzle():
    """Feature: sudoku-solver, Edge case: 17 clues (minimum for unique solution)"""
    puzzle = load_test_puzzle('minimal_17.txt')
    
    result = solver.solve(puzzle)
    
    # May be unsolvable by logic alone
    assert result.status in [SolveStatus.COMPLETE, SolveStatus.PARTIAL]
    assert result.cells_filled >= 17
```

### Test Organization

```
tests/
├── unit/
│   ├── test_parser.py
│   ├── test_constraint_engine.py
│   ├── test_logger.py
│   ├── test_formatter.py
│   ├── test_validator.py
│   └── test_cli.py
├── property/
│   ├── test_parsing_properties.py
│   ├── test_solving_properties.py
│   ├── test_logging_properties.py
│   ├── test_validation_properties.py
│   └── test_output_properties.py
├── integration/
│   └── test_end_to_end.py
└── fixtures/
    ├── valid_puzzles/
    ├── invalid_puzzles/
    └── solutions/
```

### Test Coverage Goals

- Line coverage: >90%
- Branch coverage: >85%
- All 19 correctness properties implemented as property tests
- All acceptance criteria covered by either property or unit tests
- All error paths tested

### Testing Tools

- **pytest**: Test runner and framework
- **Hypothesis**: Property-based testing library
- **coverage.py**: Code coverage measurement
- **pytest-timeout**: Prevent infinite loops in solving logic

