class Employee:

    def __init__(self):
        print("Employee class initialized")
    def __del__(self):
        print("Employee class destroyed")
object = Employee()
del object