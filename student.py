
def student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }


if __name__ == "__main__":
    name = input("Enter Student Name: ")
    usn = input("Enter USN: ")
    college = input("Enter College Name: ")
    city = input("Enter City: ")

    details = student_details(name, usn, college, city)

    print("\nStudent Details")
    print("Name:", details["name"])
    print("USN:", details["usn"])
    print("College:", details["college"])
    print("City:", details["city"])
