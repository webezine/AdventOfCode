# new_day.py
import sys
from pathlib import Path
import shutil

BASE_DIR = Path(__file__).resolve().parent
SOLUTIONS_DIR = BASE_DIR / "solutions"
INPUTS_DIR = BASE_DIR / "inputs"
TEMPLATE = BASE_DIR / "template.py"

def create_day(day: int):
    SOLUTIONS_DIR.mkdir(exist_ok=True)
    INPUTS_DIR.mkdir(exist_ok=True)

    solution_file = SOLUTIONS_DIR / f"day{day:02}.py"
    input_file = INPUTS_DIR / f"day{day:02}.txt"

    if not TEMPLATE.exists():
        raise FileNotFoundError(f"Template not found: {TEMPLATE}")

    # Copy template first so you always get content
    if not solution_file.exists():
        shutil.copyfile(TEMPLATE, solution_file)
        print(f"Created {solution_file} from template")
        # Inject day number after copy
        content = solution_file.read_text(encoding="utf-8")
        content = content.replace("Day XX", f"Day {day:02}")
        solution_file.write_text(content, encoding="utf-8")
    else:
        print(f"{solution_file} already exists")

    if not input_file.exists():
        input_file.touch()
        print(f"Created {input_file}")
    else:
        print(f"{input_file} already exists")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python new_day.py <day_number>")
        sys.exit(1)
    day = int(sys.argv[1])
    create_day(day)