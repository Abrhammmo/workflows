"""Tests for the greeting module."""
import pytest
from greeting import greet


class TestGreet:
    """Test cases for the greet function."""
    
    def test_greet_with_name(self) -> None:
        """Test greeting with a regular name."""
        result = greet("Alice")
        assert result == "Hello, Alice!"
    
    def test_greet_with_empty_string(self) -> None:
        """Test greeting with an empty string."""
        result = greet("")
        assert result == "Hello, !"
    
    def test_greet_with_world(self) -> None:
        """Test greeting with 'World'."""
        result = greet("World")
        assert result == "Hello, World!"
