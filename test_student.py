
from student import student_details

def test_student_name():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi",
                        "tanushree@gmail.com")
    assert s["name"] == "Tanushree Bafna"

def test_student_usn():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi",
                        "tanushree@gmail.com")
    assert s["usn"] == "01FE25BCA266"

def test_college_name():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi",
                        "tanushree@gmail.com")
    assert s["college"] == "KLE Technological University"

def test_city():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi",
                        "tanushree@gmail.com")
    assert s["city"] == "Hubballi"

def test_email():
    s = student_details("Tanushree Bafna", "01FE25BCA266",
                        "KLE Technological University", "Hubballi",
                        "tanushree@gmail.com")
    assert s["email"] == "tanushree@gmail.com"
