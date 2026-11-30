
"""Marks Tool - print a short report for a list of marks."""

from config import load_env
<<<<<<< Updated upstream
from stats import average, highest, lowest, pass_count
=======
from stats import average, highest, lowest
>>>>>>> Stashed changes

MARKS = [72, 65, 88, 91, 54]


def main():
    settings = load_env()
    pass_mark = int(settings["PASS_MARK"])

    print(settings["APP_NAME"])
    print("Count:", len(MARKS))
    print("Average:", average(MARKS))
    print("Highest:", highest(MARKS))
    print("Lowest:", lowest(MARKS))
<<<<<<< Updated upstream
    print("Pass Count:", pass_count(MARKS, pass_mark))
=======
>>>>>>> Stashed changes


if __name__ == "__main__":
    main()

