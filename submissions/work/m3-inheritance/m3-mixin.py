class DescribeMixin:
    def describe(self):
        attrs = ", ".join(f"{k}={repr(v)}" for k, v in vars(self).items())
        return f"{type(self).__name__}({attrs})"


class Person:
    def __init__(self, name):
        self.name = name


class Point(DescribeMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Student(DescribeMixin, Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks


print(Point(2, 3).describe())
print(Student("Asha", 91).describe())