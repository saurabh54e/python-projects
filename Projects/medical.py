# 3. Patient Medical History Manager
class InvalidPatientID(Exception):
    pass

def validate_patient_id(pid):
    return re.match(r'^PAT-\d{5}$', pid)

def add_patient():
    pid = input("Enter Patient ID (PAT-12345): ")
    if not validate_patient_id(pid):
        raise InvalidPatientID("Invalid patient ID format")

    name = input("Enter name: ")
    age = input("Enter age: ")
    symptoms = input("Enter symptoms: ")
    diagnosis = input("Enter diagnosis: ")

    with open(f"{pid}.txt", "a") as f:
        f.write(f"Name: {name}, Age: {age}, Symptoms: {symptoms}, Diagnosis: {diagnosis}\n")
    print("Patient record added.")

def fetch_history():
    pid = input("Enter Patient ID to fetch history: ")
    if not validate_patient_id(pid):
        raise InvalidPatientID("Invalid patient ID format")

    try:
        with open(f"{pid}.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("Patient record not found.")

def delete_record():
    import os
    pid = input("Enter Patient ID to delete record: ")
    if not validate_patient_id(pid):
        raise InvalidPatientID("Invalid patient ID format")

    try:
        os.remove(f"{pid}.txt")
        print("Record deleted successfully.")
    except FileNotFoundError:
        print("Record does not exist.")
# add_patient()
# fetch_history()
# delete_record()

add_patient("utsav")
fetch_history("utsav")