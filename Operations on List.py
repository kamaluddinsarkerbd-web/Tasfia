classmates = ["Aiden", "Paula", "Ricky", "Sonia", "Dan"]
print("Class List:", classmates)

print("Total students:", len(classmates))
print("First:", classmates[0], "| Last:" , classmates[-1])
print("First three:", classmates[:3])

def remove_students(names, name):
    if name in names:
        names.remove(name)
        return True
    return False

classmates.append("Maria")
leaver = input("Which student leaves the class? ")
print("Remove", leaver + ":", remove_students(classmates, "Kevin"))
classmates.sort()
print("Sorted:", classmates)

teacher = {"name": "Mr. Smith", "subject": "Python", "experience": 5}
print("\nTeacher:", teacher)

print("Subject:", teacher["subject"])
print("Email:", teacher.get("email", "Not Found"))
teacher["experience"] = 6
teacher["room"] = "Lab 2"
teacher.pop("experience")
print("Updated teacher:", teacher)

roll_number = [1,2,3,4,5]
directory = dict(zip(roll_number, classmates))
print("\nDirectory:", directory)

def find_by_roll(book, roll):
    return book.get(roll, "No student with that roll number")

roll = int(input("Roll number to look up? "))
print(f"Roll {roll}:", find_by_roll(directory, roll))
print("Roll 9:", find_by_roll(directory,9))

empty_class = []
print("Empty class:", len(empty_class), empty_class[:3],
remove_students(empty_class, "Dan"))