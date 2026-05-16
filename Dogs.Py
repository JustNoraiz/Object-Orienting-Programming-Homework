class dog:
    animal="dog"
    def __init__(self,name,age):
        self.name=name
        self.age=age
an=dog("Dogness I",14)
print("I have a pet and it a",an.animal)
print("The name of my dog is",an.name)
print("The age of my dog is",an.age)
random=dog("Dogo III",7)
print("I have a pet and it a",random.animal)
print("The name of my dog is",random.name)
print("The age of my dog is",random.age)