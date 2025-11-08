"""
Test module for main.py

This module contains test cases for all functions and classes in main.py
"""

import json
from datetime import datetime

import pytest

from src.main import (
    DataProcessor,
    example_function,
    fibonacci,
    parse_json_safely,
)


class TestDataProcessor:
    """Test cases for DataProcessor class"""

    def test_initialization(self):
        """Test DataProcessor initialization"""
        processor = DataProcessor("test-processor")
        assert processor.name == "test-processor"
        assert processor.data == []
        assert processor.processed_count == 0

    def test_default_initialization(self):
        """Test DataProcessor with default name"""
        processor = DataProcessor()
        assert processor.name == "default"

    def test_add_data(self):
        """Test adding data to processor"""
        processor = DataProcessor("test")
        test_item = {"id": 1, "value": 100}

        processor.add_data(test_item)
        assert len(processor.data) == 1
        assert processor.data[0] == test_item

        # Add another item
        test_item2 = {"id": 2, "value": 200}
        processor.add_data(test_item2)
        assert len(processor.data) == 2

    def test_process_data(self):
        """Test data processing functionality"""
        processor = DataProcessor("test-processor")
        items = [
            {"id": 1, "name": "Item 1"},
            {"id": 2, "name": "Item 2"},
        ]

        for item in items:
            processor.add_data(item)

        processed = processor.process_data()

        assert len(processed) == 2
        assert processor.processed_count == 2

        # Check that processed items have required fields
        for p_item in processed:
            assert "processed_at" in p_item
            assert "processor" in p_item
            assert p_item["processor"] == "test-processor"
            assert "id" in p_item
            assert "name" in p_item

    def test_get_statistics(self):
        """Test getting processor statistics"""
        processor = DataProcessor("stats-test")
        processor.add_data({"id": 1})
        processor.add_data({"id": 2})
        processor.process_data()

        stats = processor.get_statistics()

        assert stats["processor_name"] == "stats-test"
        assert stats["total_items"] == 2
        assert stats["processed_count"] == 2
        assert "timestamp" in stats


class TestExampleFunction:
    """Test cases for example_function"""

    def test_basic_multiplication(self):
        """Test basic multiplication"""
        assert example_function(10) == 15.0  # Default multiplier is 1.5
        assert example_function(10, 2.0) == 20.0
        assert example_function(5, 3.0) == 15.0

    def test_zero_value(self):
        """Test with zero value"""
        assert example_function(0) == 0.0
        assert example_function(0, 100) == 0.0

    def test_negative_values(self):
        """Test with negative values"""
        assert example_function(-10, 2.0) == -20.0
        assert example_function(10, -2.0) == -20.0
        assert example_function(-10, -2.0) == 20.0

    def test_float_values(self):
        """Test with float input values"""
        result = example_function(10.5, 2.0)
        assert result == 21.0


class TestFibonacci:
    """Test cases for fibonacci function"""

    def test_fibonacci_zero(self):
        """Test fibonacci with n=0"""
        assert fibonacci(0) == []

    def test_fibonacci_one(self):
        """Test fibonacci with n=1"""
        assert fibonacci(1) == [0]

    def test_fibonacci_two(self):
        """Test fibonacci with n=2"""
        assert fibonacci(2) == [0, 1]

    def test_fibonacci_sequence(self):
        """Test fibonacci sequence generation"""
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_fibonacci_negative(self):
        """Test fibonacci with negative input"""
        assert fibonacci(-5) == []

    def test_fibonacci_large(self):
        """Test fibonacci with larger number"""
        result = fibonacci(15)
        assert len(result) == 15
        assert result[0] == 0
        assert result[1] == 1
        assert result[-1] == 377  # 15th Fibonacci number


class TestParseJsonSafely:
    """Test cases for parse_json_safely function"""

    def test_valid_json(self):
        """Test parsing valid JSON"""
        json_string = '{"key": "value", "number": 42}'
        result = parse_json_safely(json_string)
        assert result == {"key": "value", "number": 42}

    def test_empty_json(self):
        """Test parsing empty JSON object"""
        assert parse_json_safely("{}") == {}

    def test_json_array(self):
        """Test parsing JSON array"""
        json_string = '[1, 2, 3, "test"]'
        result = parse_json_safely(json_string)
        assert result == [1, 2, 3, "test"]

    def test_nested_json(self):
        """Test parsing nested JSON"""
        json_string = '{"outer": {"inner": "value", "number": 123}}'
        result = parse_json_safely(json_string)
        assert result == {"outer": {"inner": "value", "number": 123}}

    def test_invalid_json(self, capsys):
        """Test parsing invalid JSON"""
        invalid_json = '{"key": invalid}'
        result = parse_json_safely(invalid_json)
        assert result is None

        # Check that error message was printed
        captured = capsys.readouterr()
        assert "Error parsing JSON" in captured.out

    def test_malformed_json(self, capsys):
        """Test parsing malformed JSON"""
        malformed = '{"key": "value"'  # Missing closing brace
        result = parse_json_safely(malformed)
        assert result is None

        captured = capsys.readouterr()
        assert "Error parsing JSON" in captured.out

    def test_empty_string(self, capsys):
        """Test parsing empty string"""
        result = parse_json_safely("")
        assert result is None

        captured = capsys.readouterr()
        assert "Error parsing JSON" in captured.out

    def test_json_with_special_characters(self):
        """Test parsing JSON with special characters"""
        json_string = '{"message": "Hello\\nWorld", "path": "C:\\\\Users\\\\test"}'
        result = parse_json_safely(json_string)
        assert result == {"message": "Hello\nWorld", "path": "C:\\Users\\test"}


# Integration tests
class TestIntegration:
    """Integration tests for combined functionality"""

    def test_process_json_data(self):
        """Test processing JSON data through DataProcessor"""
        json_string = '{"items": [{"id": 1, "value": 100}, {"id": 2, "value": 200}]}'
        parsed_data = parse_json_safely(json_string)

        assert parsed_data is not None

        processor = DataProcessor("json-processor")
        for item in parsed_data.get("items", []):
            processor.add_data(item)

        processed = processor.process_data()
        assert len(processed) == 2

        # Verify Fibonacci values in processed data
        for i, item in enumerate(processed):
            fib_values = fibonacci(
                item["value"] // 50
            )  # Scale down for reasonable sequence
            assert len(fib_values) > 0

    def test_statistical_calculations(self):
        """Test using example_function for statistical calculations"""
        processor = DataProcessor("calc-processor")
        values = [10, 20, 30, 40, 50]

        for i, val in enumerate(values):
            calculated = example_function(val, 0.1)  # 10% of value
            processor.add_data({"id": i, "original": val, "calculated": calculated})

        assert len(processor.data) == 5
        stats = processor.get_statistics()
        assert stats["total_items"] == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
