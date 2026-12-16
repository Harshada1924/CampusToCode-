# grade.py  -  our own MODULE (Q7)
# A module is just a .py file. main.py will import this file
# and use the function written here.

def get_grade(marks):
    """Return the grade letter for the given marks."""
    if marks >= 90:          # 90 and above
        return "A+"
    elif marks >= 75:        # 75 to 89
        return "A"
    elif marks >= 60:        # 60 to 74
        return "B"
    elif marks >= 50:        # 50 to 59
        return "C"
    elif marks >= 40:        # 40 to 49 (pass marks)
        return "D"
    else:                    # below 40
        return "Fail"