class Person:
    def __init__(self, name):
        self.name = name


class Staff(Person):
    def __init__(self, name):
        super().__init__(name)


class Academic(Staff):
    def __init__(self, name, publications):
        super().__init__(name)
        self.publications = publications

    def show_publications(self):
        print("Number of publications:", self.publications)


class General(Staff):
    def __init__(self, name, pay_rate):
        super().__init__(name)
        self.pay_rate = pay_rate

    def show_pay_rate(self):
        print("Pay rate:", self.pay_rate)


# Create Academic object
lecturer = Academic("John", 5)

# Create General Staff object
staff = General("Mary", 25)

# Display results
print("Lecturer:", lecturer.name)
lecturer.show_publications()

print()

print("General Staff:", staff.name)
staff.show_pay_rate()