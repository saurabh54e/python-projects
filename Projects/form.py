import re

def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def is_valid_phone(phone):
    pattern = r'^[6-9]\d{9}$'
    return re.match(pattern, phone)

def validate_form(name, age, email, phone, course):
    errors = []

    if not name.strip():
        errors.append("Name cannot be empty.")
    if not age.isdigit() or not (16 <= int(age) <= 100):
        errors.append("Age must be a number between 16 and 100.")
    if not is_valid_email(email):
        errors.append("Invalid email format.")
    if not is_valid_phone(phone):
        errors.append("Invalid phone number format (must be 10 digits, start with 6-9).")
    if not course.strip():
        errors.append("Course cannot be empty.")

    return errors

def main():
    print("=== University Admission Form ===")
    
    try:
        name = input("Enter your name: ")
        age = input("Enter your age: ")
        email = input("Enter your email: ")
        phone = input("Enter your phone number: ")
        course = input("Enter your course: ")

        errors = validate_form(name, age, email, phone, course)

        if not errors:
            with open("valid_entries.txt", "a") as valid_file:
                valid_file.write(f"{name}, {age}, {email}, {phone}, {course}\n")
            print("✔ Your data has been recorded as VALID.")
        else:
            with open("invalid_entries.txt", "a") as invalid_file:
                invalid_file.write(f"{name}, {age}, {email}, {phone}, {course} - Errors: {', '.join(errors)}\n")
            print("✖ Your data is INVALID. Errors:")
            for error in errors:
                print(" -", error)

    except Exception as e:
        print("Something went wrong:", str(e))

if __name__ == "__main__":
    main()
