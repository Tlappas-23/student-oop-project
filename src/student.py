from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Student:
    """
    A simple Student model.

    Attributes:
        name: Student's full name
        email: Student's email address
        grades: A list of integer grades
    """
    name: str
    email: str
    grades: List[int] = field(default_factory=list)

    def add_grade(self, grade: int) -> None:
        """
        Adds a grade to the student's grades list.

        I’m keeping this defensive: validate type + range so the list stays clean.
        """
        if not isinstance(grade, int):
            raise TypeError("Grade must be an integer.")
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100.")
        self.grades.append(grade)

    def average_grade(self) -> float:
        """
        Returns the average grade.

        If there are no grades, average is 0.0 (prevents divide-by-zero).
        """
        if len(self.grades) == 0:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def display_info(self) -> None:
        """
        Prints student info in a readable way.
        """
        print("--------------------------------------------------")
        print(f"Name:   {self.name}")
        print(f"Email:  {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Avg:    {self.average_grade():.2f}")

    def grades_tuple(self) -> Tuple[int, ...]:
        """
        Returns grades as a tuple.
        This is for practicing tuples + showing immutability.
        """
        return tuple(self.grades)
