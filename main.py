from db import collection
from crud import create_student,read,update_student,delete_student

if __name__ == "__main__":
    student1 = {"name": "Doro Pesch", "age": 50, "degree": "Computer Science"}
    student2 = {"name": "Patrick Smith", "age": 22, "degree": "Engineering"}

    create_student(collection, student1)
    create_student(collection, student2)

    read(collection)

    update_student(collection, "name", "Doro Pesch", "degree", "Music")
    read(collection)

    delete_student(collection, "name", "Patrick Smith")
    read(collection)