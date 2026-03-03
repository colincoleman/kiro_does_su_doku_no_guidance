"""Unit tests for Command Line Interface."""
import subprocess
import sys
import tempfile
import os
from pathlib import Path


class TestCLI:
    """Tests for command line interface."""
    
    def test_no_arguments_shows_usage(self):
        """Test that running without arguments shows usage instructions.
        
        Validates: Requirement 7.2
        """
        result = subprocess.run(
            [sys.executable, "sudoku_solver.py"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode != 0
        assert "Usage:" in result.stdout
        assert "python sudoku_solver.py <puzzle_file>" in result.stdout
    
    def test_file_not_found_error(self):
        """Test that non-existent file shows error with file path.
        
        Validates: Requirement 7.3
        """
        nonexistent_file = "this_file_does_not_exist_12345.txt"
        
        result = subprocess.run(
            [sys.executable, "sudoku_solver.py", nonexistent_file],
            capture_output=True,
            text=True
        )
        
        assert result.returncode != 0
        assert "Error:" in result.stdout
        assert "File not found" in result.stdout
        assert nonexistent_file in result.stdout
    
    def test_successful_solve_exit_code(self):
        """Test that successful solve returns exit code 0.
        
        Validates: Requirement 7.5
        """
        # Create a temporary file with a simple puzzle
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            # Very simple puzzle with only one empty cell
            f.write("534678912672195348198342567859761423426853791713924856961537284287419635345286179")
            temp_file = f.name
        
        try:
            result = subprocess.run(
                [sys.executable, "sudoku_solver.py", temp_file],
                capture_output=True,
                text=True
            )
            
            assert result.returncode == 0
        finally:
            os.unlink(temp_file)
    
    def test_parse_error_exit_code(self):
        """Test that parse error returns non-zero exit code.
        
        Validates: Requirement 7.6
        """
        # Create a temporary file with invalid content
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("invalid content")
            temp_file = f.name
        
        try:
            result = subprocess.run(
                [sys.executable, "sudoku_solver.py", temp_file],
                capture_output=True,
                text=True
            )
            
            assert result.returncode != 0
            assert "Error:" in result.stdout
        finally:
            os.unlink(temp_file)
    
    def test_output_to_stdout(self):
        """Test that output is written to standard output.
        
        Validates: Requirement 7.4
        """
        # Create a temporary file with a simple puzzle
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("534678912672195348198342567859761423426853791713924856961537284287419635345286179")
            temp_file = f.name
        
        try:
            result = subprocess.run(
                [sys.executable, "sudoku_solver.py", temp_file],
                capture_output=True,
                text=True
            )
            
            # Output should be in stdout, not stderr
            assert len(result.stdout) > 0
            # Should contain grid output (numbers and separators)
            assert "5" in result.stdout
            assert "|" in result.stdout or "-" in result.stdout
        finally:
            os.unlink(temp_file)
