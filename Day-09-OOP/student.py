class Student:
    def __init__(self,name,course):
        self.name = name
        self.course = course
    
    def show(self):
        print("Student Name: ", self.name)
        print("Student Course: ", self.course)
    
student = Student("Karthik","Java")   
student.show()