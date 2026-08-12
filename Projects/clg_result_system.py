students = {}

def add_result():
    name = input("Student Name: ")
    marks = []
    for subject in ["Math", "Science", "English", "Social science"]:
        marks.append(int(input(f"Enter marks for {subject}: ")))
    gpa = sum(marks) / len(marks)
    students[name] = {"marks": marks, "GPA": round(gpa, 2)}

def show_results():
    for name, data in students.items():
        print(f"{name} - Marks: {data['marks']} | GPA: {data['GPA']}")

while True:
    print("\n1. Add Result\n2. View Results\n3. Exit")
    ch = input("Choice: ")
    if ch == '1':
        add_result()
    elif ch == '2':
        show_results()
    elif ch == '3':
        break
