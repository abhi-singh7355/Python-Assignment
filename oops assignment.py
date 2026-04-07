from datetime import date

class Person:
  def __init__(self,name,country,dob):
    self.name = name
    self.country = country
    self.dob = dob

  def display_age(self,):
    today = date.today()
    birth_date = date(self.dob[0], self.dob[1], self.dob[2])


    age = today.year - birth_date.year

    return age

p = Person('Abhishek', 'India', (2000, 8, 29))

print(p.name)
print(p.country)
print('Age of the person: ',p.display_age())




# Create a calculator

class Calculator:
  
  def add(self, a,b):
    return a+b 
  
  def sub(self, a,b):
    return a-b

  def multiply(self,a,b):
    return a*b

  def division(self,a,b):
    if b==0:
      return 'Error: Zero division error is not allowed '
    else:
      return a/b

c = Calculator()
print('Addition of two number: ', c.add(12,13))
print('Subtraction of two number: ',c.sub(50,20))
print('Multiplication of two number: ',c.multiply(10,2))
print('Division of two number: ',c.division(12,6))
