import json
import os

file = "students.json"

def load():
    if os.path.exists(file):
        return json.load(open(file))
    return []

def save(s):
    json.dump(s, open(file, "w"), indent=4)

def add():
    s = load()
    id = input("Enter ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    mobile = input("Enter Contact: ")

    s.append({"id":id, "name":name, "age":age,
              "course":course, "mobile":mobile})
    save(s)
    print("Student Added!")

def update():
    s = load()
    id = input("Enter ID: ")

    for x in s:
        if x["id"] == id:
            x["name"] = input("New Name: ")
            x["age"] = input("New Age: ")
            x["course"] = input("New Course: ")
            x["mobile"] = input("New Contact: ")
            save(s)
            print("Student Updated!")
            return
    print("Student Not Found!")

def view():
    s = load()
    for x in s:
        print(x)

def delete():
    s = load()
    id = input("Enter ID: ")
    s = [x for x in s if x["id"] != id]
    save(s)
    print("Student Deleted!")

def menu():
    while True:
        print("\n=====WELCOME TO SMS=====")
        print("1. Add new student")
        print("2. Update student")
        print("3. View students")
        print("4. Delete student")
        print("5. Exit")

        ch = int(input("Enter your choice (1 to 5): "))

        if ch == 1:
            add()
        elif ch == 2:
            update()
        elif ch == 3:
            view()
        elif ch == 4:
            delete()
        elif ch == 5:
            print("Thank You...")
            break
        else:
            print("Enter valid choice")

menu()
