# utils.py
from pathlib import Path

def load_lines(day: int, strip: bool = True) -> list[str]:
    """
    Load the puzzle input for a given day as a list of lines.
    
    Args:
        day (int): The day number (e.g., 1 for day01.txt).
        strip (bool): Whether to strip whitespace/newlines from each line.
    
    Returns:
        list[str]: List of lines from the input file.
    """
    input_path = Path(__file__).parent / "inputs" / f"day{day:02}.txt"
    with open(input_path, encoding="utf-8") as f:
        if strip:
            return [line.strip() for line in f]
        else:
            return f.readlines()

def load_input(day: int) -> str:
    input_path = Path(__file__).parent / "inputs" / f"day{day:02}.txt"
    with open(input_path, encoding="utf-8") as f:
        return f.read().strip()

def split_by_comma(text: str) -> list[str]:
    """
    Split a string by commas into a list of clean items.
    
    Args:
        text (str): Input string, e.g. "apple, banana, cherry"
    
    Returns:
        list[str]: List of items with whitespace stripped.
    """
    return [item.strip() for item in text.split(",") if item.strip()]
