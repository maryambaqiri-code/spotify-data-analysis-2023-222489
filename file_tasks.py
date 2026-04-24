# Text File Handling
with open("student_info.txt", "w") as file:
    file.write("C12\nC23\nC44\n")

with open("student_info.txt", "a") as file:
    file.write("C55\nC66\nC77\nC88\n")

with open("student_info.txt", "r") as file:
    for line in file:
        print(line.strip())

# CSV Handling
with open("students.csv", "r") as file:
    next(file)
    for line in file:
        name, section, age = line.strip().split(",")
        print(f"{name} is in section {section}, her age is {age}")
