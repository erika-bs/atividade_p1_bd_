from db import collection

def create_student(collection,data):
    if collection.find_one({"name": data["name"]}):
        print("Aluno já esta cadastrado!")
    else:
        r = collection.insert_one(data)
        print("Aluno cadastrado com sucesso.")

def read(collection):
    print("Alunos cadastrados:")
    for aluno in collection.find():
        print(aluno)

def update_student(collection, key_field, key_value, field_to_change, new_value):
    query = {key_field: key_value}
    update = {"$set": {field_to_change: new_value}}
    result = collection.update_one(query, update)
    print("Cadastro alterado com sucesso.")

def delete_student(collection, key_field, key_value):
    query = {key_field: key_value}
    result = collection.delete_one(query)
    print("Aluno deletado com sucesso.")