# Implementation Plan: Sudoku Solver

## Overview

This plan implements a Python-based Sudoku solver that uses pure logical deduction without guessing. The implementation follows a pipeline architecture: parsing → constraint solving → logging → validation → output formatting. Tasks are organized to build incrementally, with early validation of core functionality through property-based tests using Hypothesis.

## Tasks

- [x] 1. Set up project structure and data models
  - Create directory structure (src/, tests/unit/, tests/property/, tests/fixtures/)
  - Implement Grid class with candidate tracking
  - Implement Result types (Ok, Err) and error types (ParseError, FileError, ValidationError)
  - Implement SolveResult and DeductionStep dataclasses
  - _Requirements: 1.7, 2.1, 3.1-3.4_

- [ ]* 1.1 Write property test for Grid candidate operations
  - **Property 5: Candidate Calculation Correctness**
  - **Validates: Requirements 2.1**

- [ ] 2. Implement Puzzle Parser
  - [x] 2.1 Create PuzzleParser class with file reading
    - Implement parse_file() method to read text files
    - Support both 9-line and 81-character formats
    - _Requirements: 1.1, 1.2, 1.3_
  
  - [x] 2.2 Add format validation
    - Implement _validate_format() to check character count and allowed characters
    - Return descriptive ParseError for invalid input
    - _Requirements: 1.4, 1.5_
  
  - [x] 2.3 Add Sudoku rule validation
    - Implement _validate_sudoku_rules() to check for duplicates in rows, columns, boxes
    - Return ParseError identifying constraint violations
    - _Requirements: 1.6_
  
  - [x] 2.4 Create Grid from validated input
    - Convert parsed input to Grid representation
    - Mark given cells vs empty cells
    - _Requirements: 1.7_

- [ ]* 2.5 Write property tests for parser
  - **Property 1: Valid Input Parsing**
  - **Property 2: Invalid Character Rejection**
  - **Property 3: Length Validation**
  - **Property 4: Sudoku Rule Validation**
  - **Validates: Requirements 1.2-1.7**

- [x] 3. Checkpoint - Verify parser functionality
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 4. Implement Constraint Engine
  - [x] 4.1 Create ConstraintEngine class with candidate management
    - Initialize with Grid and SolutionLogger
    - Implement _update_candidates() to calculate candidates based on constraints
    - _Requirements: 2.1_
  
  - [x] 4.2 Implement naked single deduction
    - Implement _apply_naked_single() to find cells with one candidate
    - _Requirements: 2.2_
  
  - [x] 4.3 Implement hidden single deduction
    - Implement _apply_hidden_single() for row, column, and box
    - Find candidates appearing once in each unit
    - _Requirements: 2.3, 2.4, 2.5_
  
  - [x] 4.4 Implement constraint propagation
    - Implement _propagate_deduction() to update candidates after each deduction
    - Remove deduced value from related cells' candidate sets
    - _Requirements: 2.6_
  
  - [x] 4.5 Implement main solving loop
    - Create solve() method that iteratively applies techniques
    - Stop when complete or no progress can be made
    - Return SolveResult with appropriate status
    - _Requirements: 2.7, 4.1, 4.2, 4.3, 4.4_

- [ ]* 4.6 Write property tests for constraint engine
  - **Property 6: Naked Single Deduction**
  - **Property 7: Hidden Single Deduction**
  - **Property 8: Constraint Propagation**
  - **Property 12: Unsolvable Puzzle Reporting**
  - **Validates: Requirements 2.2-2.6, 4.1-4.4**

- [ ] 5. Implement Solution Logger
  - [x] 5.1 Create SolutionLogger class
    - Implement log_deduction() to record step details
    - Implement get_log() to return chronological log
    - Store DeductionStep objects with all required metadata
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5, 3.6_

- [ ]* 5.2 Write property tests for logger
  - **Property 9: Deduction Logging Completeness**
  - **Property 10: Log Chronological Order**
  - **Property 11: Log Completeness**
  - **Validates: Requirements 3.1-3.6**

- [x] 6. Integrate logger with constraint engine
  - Modify ConstraintEngine to call logger.log_deduction() after each deduction
  - Pass technique name and step number
  - _Requirements: 3.1-3.4_

- [x] 7. Checkpoint - Verify solving and logging
  - Ensure all tests pass, ask the user if questions arise.

- [ ] 8. Implement Validator
  - [x] 8.1 Create Validator class
    - Implement validate_solution() as main entry point
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_
  
  - [x] 8.2 Implement constraint checking methods
    - Implement _check_rows() to verify each row has 1-9 exactly once
    - Implement _check_columns() to verify each column has 1-9 exactly once
    - Implement _check_boxes() to verify each 3x3 box has 1-9 exactly once
    - Implement _check_original_values() to verify given values unchanged
    - _Requirements: 6.1, 6.2, 6.3, 6.4_
  
  - [x] 8.3 Add validation error reporting
    - Return ValidationError with constraint type and location on failure
    - _Requirements: 6.5_

- [ ]* 8.4 Write property tests for validator
  - **Property 15: Solution Validation**
  - **Property 16: Validation Failure Reporting**
  - **Validates: Requirements 6.1-6.5**

- [ ] 9. Implement Output Formatter
  - [x] 9.1 Create OutputFormatter class
    - Implement format_grid() to display 9x9 grid with visual separators
    - Add separators between 3x3 boxes (horizontal and vertical lines)
    - Mark empty cells with placeholder character
    - _Requirements: 5.1, 5.2, 5.4_
  
  - [x] 9.2 Add visual distinction for given vs deduced values
    - Use different formatting (bold, color, or markers) for given values
    - Ensure deduced values are clearly distinguishable
    - _Requirements: 5.3_

- [ ]* 9.3 Write property tests for formatter
  - **Property 13: Output Format Structure**
  - **Property 14: Given vs Deduced Distinction**
  - **Validates: Requirements 5.1-5.4**

- [ ] 10. Implement Command Line Interface
  - [x] 10.1 Create main entry point
    - Accept file path as command line argument
    - Display usage instructions when no argument provided
    - _Requirements: 7.1, 7.2_
  
  - [x] 10.2 Add file error handling
    - Check if file exists before parsing
    - Display error message with file path if not found
    - _Requirements: 7.3_
  
  - [x] 10.3 Wire all components together
    - Create pipeline: Parser → Engine → Validator → Formatter
    - Handle errors at each stage with appropriate messages
    - Display solution or error to standard output
    - _Requirements: 7.4_
  
  - [x] 10.4 Implement exit code handling
    - Return 0 on successful solve
    - Return non-zero on any error (parse, file, validation)
    - _Requirements: 7.5, 7.6_

- [ ]* 10.5 Write property tests for CLI
  - **Property 17: File Error Handling**
  - **Property 18: Output Destination**
  - **Property 19: Exit Code Correctness**
  - **Validates: Requirements 7.3-7.6**

- [ ]* 11. Write unit tests for specific examples
  - Test known easy puzzle with verified solution
  - Test minimal clue puzzle (17 clues)
  - Test already solved puzzle
  - Test empty puzzle (all underscores)
  - Test puzzle with single empty cell
  - _Requirements: All requirements (integration validation)_

- [ ]* 12. Write integration tests
  - Test end-to-end flow from file to output
  - Test error propagation through pipeline
  - Test partial solution output for unsolvable puzzles
  - _Requirements: All requirements (end-to-end validation)_

- [x] 13. Create test fixtures
  - Create fixtures/valid_puzzles/ with sample puzzles
  - Create fixtures/invalid_puzzles/ with malformed inputs
  - Create fixtures/solutions/ with verified solutions
  - _Requirements: Testing infrastructure_

- [x] 14. Final checkpoint - Complete testing and validation
  - Run all unit tests and property tests
  - Verify code coverage meets goals (>90% line, >85% branch)
  - Test with various puzzle difficulties
  - Ensure all tests pass, ask the user if questions arise.

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
- Property tests use Hypothesis with minimum 100 iterations
- All property tests tagged with: `# Feature: sudoku-solver, Property {N}: {title}`
- Checkpoints ensure incremental validation of core functionality
- Python type hints should be used throughout for clarity
- Result type pattern avoids exceptions for expected failures
