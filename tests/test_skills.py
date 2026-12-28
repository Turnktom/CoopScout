import pytest

from coopscout.skills import find_skills, is_student_role


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("JavaScript only", {"JavaScript"}),
        ("Java and JavaScript", {"Java", "JavaScript"}),
        ("Modern C++, or C#.", {"C++", "C#"}),
        ("PostgreSQL on AWS", {"SQL", "AWS"}),
        ("React.js with CI/CD", {"React", "CI/CD"}),
        ("react to incidents", set()),
        ("digital legit work", set()),
        ("", set()),
        ("Microsoft Excel and Tableau", {"Excel", "Tableau"}),
        ("you will excel at teamwork", set())
        
    ],
)
def test_find_skills(text, expected):
    assert find_skills(text) == expected


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("Software Engineer Intern", True),
        ("Data Coop Student", True),
        ("Developer Co-op, Summer 2027", True),
        ("International Sales Lead", False),
        ("Internal Tools Engineer", False),
        ("Summer Internships", True)
    ],
)
def test_is_student_role(title, expected):
    assert is_student_role(title) is expected
