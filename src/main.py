from student import Student
from utils import get_student_by_email, is_valid_email, count_grades_above


def main() -> None:
    # ==========================================================
    # Part 2 — Create 3 student objects with initial grades
    # ==========================================================
    # I'm choosing realistic-looking grades. You can swap these out.

    s1 = Student(name="Tom Lappas", email="tom@school.com", grades=[88, 92, 79])
    s2 = Student(name="Mia Chen", email="mia.chen@school.com", grades=[95, 91, 84])
    s3 = Student(name="Jordan Smith", email="jordan_smith@school.com", grades=[73, 85, 90])

    students = [s1, s2, s3]

    # Add 2 new grades to each student using add_grade()
    # I'm doing this explicitly so it's obvious what's happening.
    s1.add_grade(86)
    s1.add_grade(93)

    s2.add_grade(89)
    s2.add_grade(97)

    s3.add_grade(88)
    s3.add_grade(76)

    # Print info and average for each student
    print("\n=== Part 2: Student Info + Averages ===")
    for s in students:
        s.display_info()

    # ==========================================================
    # Part 3 — Dictionary & Set Integration
    # ==========================================================
    print("\n=== Part 3: Dictionary lookup + Unique Grades Set ===")

    # Map email -> Student object
    student_dict = {s.email: s for s in students}

    # Demonstrate safe lookup
    lookup_email = "mia.chen@school.com"
    found = get_student_by_email(student_dict, lookup_email)

    if found:
        print(f"Lookup success for '{lookup_email}': {found.name}")
    else:
        print(f"Lookup failed for '{lookup_email}' (not found).")

    # Also show what happens if you look up an email that doesn't exist
    missing_email = "not.real@school.com"
    missing = get_student_by_email(student_dict, missing_email)
    print(f"Lookup for missing '{missing_email}': {missing}")

    # Create a set of all unique grades across all students
    unique_grades = set()
    for s in students:
        for g in s.grades:
            unique_grades.add(g)

    print(f"Unique grades across all students: {unique_grades}")

    # ==========================================================
    # Part 4 — Tuple Practice (immutability demo)
    # ==========================================================
    print("\n=== Part 4: Tuples are immutable ===")

    # We'll grab a tuple version of grades and try to change it.
    grades_t = s1.grades_tuple()
    print(f"{s1.name} grades tuple: {grades_t}")

    try:
        # Tuples do not support item assignment, this should crash
        grades_t[0] = 100  # type: ignore
    except TypeError as e:
        print("Tried to change a tuple value -> tuples are immutable.")
        print(f"Caught exception: {e}")

    # ==========================================================
    # Part 5 — List Operations
    # ==========================================================
    print("\n=== Part 5: List operations (pop, first/last, len) ===")

    for s in students:
        # Remove last grade
        removed = s.grades.pop()
        print(f"\n{s.name} -> popped last grade: {removed}")

        # Access first and last grade (only if grades exist)
        if len(s.grades) > 0:
            first_grade = s.grades[0]
            last_grade = s.grades[-1]
            print(f"First grade: {first_grade}")
            print(f"Last grade:  {last_grade}")
        else:
            print("No grades left after pop.")

        print(f"Total grades now: {len(s.grades)}")

    # ==========================================================
    # Part 6 — Bonus (Optional)
    # ==========================================================
    print("\n=== Part 6 (Bonus): Email validation + count grades above 90 ===")

    for s in students:
        valid = is_valid_email(s.email)
        print(f"{s.email} -> valid format? {valid}")

    above_90 = count_grades_above(students, threshold=90)
    print(f"Count of grades > 90 across all students: {above_90}")


if __name__ == "__main__":
    main()
