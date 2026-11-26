
def student_details(name, usn, college, city, email):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city,
        "email": email
    }


if __name__ == "__main__":
    name = input("Enter Student Name: ")
    usn = input("Enter USN: ")
    college = input("Enter College Name: ")
    city = input("Enter City: ")
    email = input("Enter Email ID: ")

    details = student_details(name, usn, college, city, email)

    print("\nStudent Details")
    print("Name:", details["name"])
    print("USN:", details["usn"])
    print("College:", details["college"])
    print("City:", details["city"])
    print("Email:", details["email"])
