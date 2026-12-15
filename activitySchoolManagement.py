from abc import ABC, abstractmethod

# ==========================================
# EXERCISE 2: Encapsulation
# REFLECTION: Why access __age through get_age()?
# Because __age is PRIVATE — it cannot be accessed or changed directly
# from outside the class. Using get_age() protects the data from accidental
# changes. This is exactly what Encapsulation is about — keeping data safe
# inside the class while providing controlled access.
# ==========================================

# ==========================================
# EXERCISE 6: Abstraction — Person becomes abstract class
# REFLECTION: Why is Person made abstract?
# Because "Person" is just a general concept — we don't create a plain "Person"
# in the school. Instead, we create specific types: Student, Teacher, etc.
# The abstract role() method forces every child class to have their own role
# implementation — it sets a rule without writing the full code.
# ==========================================
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute — Encapsulation

    def get_age(self):
        return self.__age  # Safe access to private data

    @abstractmethod
    def role(self):
        pass  # Abstract method — must be implemented by child classes


# ==========================================
# EXERCISE 3: Inheritance — Student class
# REFLECTION: How does Student inherit from Person?
# By writing Student(Person), Student automatically gets all attributes and
# methods from Person — name, __age, get_age() — without writing them again.
# We only add what's different: study() and our own version of role().
# ==========================================
class Student(Person):
    def study(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


# ==========================================
# EXERCISE 4: Inheritance — Teacher class
# ==========================================
class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


# ==========================================
# EXERCISE 7: Principal class
# ==========================================
class Principal(Person):
    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


# ==========================================
# EXERCISE 8: Guidance Counselor class
# ==========================================
class GuidanceCounselor(Person):
    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is a guidance counselor")


# ==========================================
# EXERCISE 5 & 9: POLYMORPHISM
# REFLECTION: Why does role() give different results?
# Even though Student, Teacher, and Principal all have a method named role(),
# each one does something different. When we loop through the list and call
# role() on each object, Python automatically uses the correct version for
# that object's class. Same method name → different behavior = POLYMORPHISM.
#
# REFLECTION: How do all 4 pillars work together?
# - ENCAPSULATION: __age is kept private, protected inside Person
# - INHERITANCE: Student/Teacher/Principal reuse everything from Person
# - POLYMORPHISM: Same role() call, different output for each class
# - ABSTRACTION: Person defines that role() MUST exist, but leaves the
#   details to each child class. One blueprint, many forms.
# ==========================================


# ==========================================
# TESTING EVERYTHING
# ==========================================
print("=" * 50)

# Student
student1 = Student("Lina", 20)
print(f"Name: {student1.name}")
print(f"Age: {student1.get_age()} (note this age is privately accessed)")
student1.study()
student1.role()

print("-" * 50)
# Teacher
teacher1 = Teacher("Mona", 30)
print(f"Name: {teacher1.name}")
print(f"Age: {teacher1.get_age()} (note this age is privately accessed)")
teacher1.teach()
teacher1.role()

print("-" * 50)
# Principal
principal1 = Principal("Mr. X", 55)
print(f"Name: {principal1.name}")
print(f"Age: {principal1.get_age()}")
principal1.manage_school()
principal1.role()

print("-" * 50)
# Guidance Counselor
counselor1 = GuidanceCounselor("Ms. Reyes", 40)
print(f"Name: {counselor1.name}")
print(f"Age: {counselor1.get_age()}")
counselor1.assist_students()
counselor1.role()

print("=" * 50)
# Polymorphism Demo
print("\n--- EXERCISE 9: Polymorphism Demo ---")
people = [
    Student("Lina", 20),
    Teacher("Mona", 30),
    Principal("Mr. X", 55)
]

for person in people:
    print(f"\nName: {person.name}")
    print(f"Age: {person.get_age()}")
    person.role()
