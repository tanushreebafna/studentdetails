
from student import student_details

def test_student_name():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi")
    assert s["name"] == "Tanushree Bafna"

def test_student_usn():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi")
    assert s["usn"] == "01FE25BCA266"

def test_college_name():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi")
    assert s["college"] == "KLE Technological University"

def test_city():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi")
    assert s["city"] == "Hubballi"
