class employee:
    
    def __init__(self,name,last,pay):
        self.name=name
        self.last=last
        self.pay=pay
        self.email=name+"."+last+"@exapmle.com"
    def fullname(self):
        return '{} {}'.format(self.name,self.last)




emp_1=employee("emad","abdi",5000)
emp_2=employee("john","movrik",2500)

print("hello world ")
print(emp_1.fullname())
print(emp_2.fullname())


# emp_1.firstname="emad"
# emp_1.lastname="abdi"
# emp_1.email="example@gmail.com"
# emp_1.pay=5000

# emp_2.firstname="john"
# emp_2.lastname="marvik"
# emp_2.email="down@compony.com"
# emp_2.pay=10000


# print(emp_1.email)
# print(emp_2.lastname)
