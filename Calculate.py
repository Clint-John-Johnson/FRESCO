class Employee:
    count=0
    def __init__(self,name,smile_meter):
        self.name=name
        self.smile_meter=smile_meter
        Employee.count+=1

    def smile_check(self):
        if self.smile_meter<5:
            return"Employee depressed"
        return"Employee Happy"

e1=Employee("Kevin",3)
e2=Employee("Jason",6)
print(e1.__dict__)
print(e2.smile_check())


