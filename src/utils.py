import re
from typing import Dict, Optional

from student import Student


def get_student_by_email(student_dict: Dict[str, Student], email: str) -> Optional[Student]:
    """
    Safely retrieve a student using dict.get().

    If the email isn't found, .get() returns None instead of throwing a KeyError.
    """
    return student_dict.get(email)


def is_valid_email(email: str) -> bool:
    """
    Bonus: Validate email format: name@domain.com

    This is a simple pattern for learning purposes, not perfect for all real emails.
    Examples that pass:
        - tom@school.com
        - jane.doe@gmail.com
    """
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email) is not None


def count_grades_above(students: list[Student], threshold: int = 90) -> int:
    """
    Bonus: Count how many grades across all students are above a threshold.
    """
    count = 0
    for s in students:
        for g in s.grades:
            if g > threshold:
                count += 1
    return count
