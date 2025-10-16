class Person:
    def __init__(self, name, age):
        self.name, self.age = name, age

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

class School:
    def __init__(self):
        self.people = []

    def add_person(self, person):
        self.people.append(person)

    def show_all(self):
        for p in self.people:
            print(vars(p))

school = School()
school.add_person(Teacher("Mr. Smith", 40, "Math"))
school.add_person(Student("Alice", 15, "Grade 10"))
school.show_all()

#1.It uses inheritance, where Student and Teacher get attributes and methods from the Person class.
#2. That shows composition, where the School class is made up of Person objects.
#3. class Club:
    #def __init__(self, name):
    #   self.name = name
    #   self.members = []  # can include both Student and Teacher

    #def add_member(self, person):
    #   self.members.append(person)

    #def show_members(self):
    #   print(f"--- {self.name} Club Members ---")
    #   for m in self.members:
    #       print(f"{m.name} ({m.__class__.__name__})")
