class Employee:
    count=0
    def __init__(self,name,smile_meter,designation,state):
        self.name=name
        self.smile_meter=smile_meter
        self.designation=designation
        self.state=state
        Employee.count+=1

    def smile_check(self):
        if self.smile_meter<5:
            return"Employee depressed"
        return"Employee Happy"



e1=Employee("Kevin",4,"testing","present")
e2=Employee("Jason",6,"development","idle")
print(Employee.count)
print(e2.smile_check())


