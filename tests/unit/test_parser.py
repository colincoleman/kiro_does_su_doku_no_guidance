"""Unit tests for PuzzleParser."""
import pytest
from src.parser import PuzzleParser
from src.result import Ok, Err
from src.errors import ParseError, FileError


class TestPuzzleParser:
    """Tests for PuzzleParser class."""
    
    def test_parse_single_line_format(self):
        """Test parsing 81-character single line format."""
        parser = PuzzleParser()
        content = "53__7____6__195____98____6_8___6___34__8_3__17___2___6_6____28____419__5____8__79"
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Ok)
        grid, given_cells = result.value
        assert grid.get_value(0, 0) == 5
        assert grid.get_value(0, 1) == 3
        assert grid.get_value(0, 2) == 0  # underscore = empty
        assert len(given_cells) > 0
    
    def test_parse_multi_line_format(self):
        """Test parsing 9 lines of 9 characters format."""
        parser = PuzzleParser()
        content = """53__7____
6__195___
_98____6_
8___6___3
4__8_3__1
7___2___6
_6____28_
___419__5
____8__79"""
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Ok)
        grid, given_cells = result.value
        assert grid.get_value(0, 0) == 5
        assert grid.get_value(0, 1) == 3
        assert grid.get_value(1, 0) == 6
    
    def test_invalid_character_count(self):
        """Test error on wrong character count."""
        parser = PuzzleParser()
        content = "123"  # Too short
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Err)
        assert "expected 81 characters, got 3" in result.error.message
    
    def test_invalid_character(self):
        """Test error on invalid character."""
        parser = PuzzleParser()
        # 81 characters but contains 'X'
        content = "X" + "_" * 80
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Err)
        assert "Invalid character 'X'" in result.error.message
    
    def test_duplicate_in_row(self):
        """Test error on duplicate value in row."""
        parser = PuzzleParser()
        # First row has two 5s
        content = "55_______" + "_" * 72
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Err)
        assert "Duplicate value in row" in result.error.message
    
    def test_duplicate_in_column(self):
        """Test error on duplicate value in column."""
        parser = PuzzleParser()
        # First column has two 5s
        content = "5" + "_" * 8 + "5" + "_" * 71
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Err)
        assert "Duplicate value in column" in result.error.message
    
    def test_duplicate_in_box(self):
        """Test error on duplicate value in 3x3 box."""
        parser = PuzzleParser()
        # Top-left box has two 5s (at positions (0,0) and (1,1))
        # This creates a duplicate in the box but not in the same row or column
        content = "5________" + "_5_______" + "_" * 63
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Err)
        assert "Duplicate value in box" in result.error.message
    
    def test_file_not_found(self):
        """Test error when file doesn't exist."""
        parser = PuzzleParser()
        
        result = parser.parse_file("nonexistent_file.txt")
        
        assert isinstance(result, Err)
        assert isinstance(result.error, FileError)
        assert "File not found" in result.error.message
    
    def test_given_cells_tracking(self):
        """Test that given cells are correctly tracked."""
        parser = PuzzleParser()
        content = "5________" + "_" * 72
        
        result = parser._parse_content(content)
        
        assert isinstance(result, Ok)
        grid, given_cells = result.value
        assert (0, 0) in given_cells
        assert len(given_cells) == 1
