"""Find skill names in a posting's text."""

import re

#Wrapping everything in \b's so things don't get mismatched for example java doesnt get matched twice in javascript 
SKILL_PATTERNS: dict[str, str] = { 
    "Python": r"\bpython\b", 
    "Java": r"\bjava\b",
    "JavaScript": r"\bjavascript\b",
    "TypeScript": r"\btypescript\b",
    "C++": r"(?<!\w)c\+\+",
    "C#": r"(?<!\w)c#",
    "SQL": r"\bsql\b|\bmysql\b|\bpostgresql\b",
    "Git": r"\bgit\b|\bgithub\b",
    "Linux": r"\blinux\b",
    "Docker": r"\bdocker\b",
    "Kubernetes": r"\bkubernetes\b",
    "AWS": r"\baws\b",
    "Azure": r"\bazure\b",
    "REST APIs": r"\brest(ful)? apis?\b",
    "API": r"\bapis?\b",
    "Machine learning": r"\bmachine learning\b",
    "LLMs": r"\bllms?\b",
    "Power BI": r"\bpower bi\b",
    "CI/CD": r"\bci/cd\b",
    "HTML": r"\bhtml5?\b",
    "CSS": r"\bcss\b",
    "React": r"\b(?-i:React)\b",
    "Excel": r"\b(?-i:Excel)\b",
    "Tableau": r"\btableau\b"
}
#checking for actual co-op posting using differnt namings and \b again is to make sure to get the actual coop not for example "cooperative bussiness manager"
STUDENT_ROLES: dict[str, str] = { 
    "Co-op": r"\bco-op\b",
    "Coop": r"\bcoop\b",
    "Intern": r"\bintern\b",
    "Interns": r"\binterns\b",
    "Internship": r"\binternships?\b",
    
}

_COMPILED = {
    name: re.compile(pattern, re.IGNORECASE) for name, pattern in SKILL_PATTERNS.items()
}
_STUDENT = {
  role: re.compile(pattern, re.IGNORECASE) for role, pattern in STUDENT_ROLES.items()
}

def find_skills(text: str) -> set[str]:
    found : set[str] = set()
    for name, pattern in _COMPILED.items():
        if pattern.search(text):
            found.add(name)
    return found
    


def is_student_role(title: str) -> bool:
    for type in _STUDENT.values():
        if type.search(title):
            return True
    return False
