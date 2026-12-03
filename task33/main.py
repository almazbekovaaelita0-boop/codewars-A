#Задача 1

class Flowers:  
    def __init__(self, name, color, price):    
        self.name = name  
        self.color = color 
        self.price = price 

    #Getter
    def get_name(self):  
        return self.name 

    def get_color(self):
        return self.get_color 

    def get_price(self):  
        return self.price   

    #Setter
    def set_name(self, name):   
        self.name = name

    def set_color(self, color):
            self.color = color 

    def set_price(self, price):
         if price > 0:
              self.price = price 
         else: 
              print("цена должна быть больше нуля!") 
    #Действие 
    def show_info(self):
         print("Цветок:", self.name)
         print("Цвет:", self.color)
         print("Цена:", self.price) 


flower = Flowers("Ликорис","синий",140)

print(flower.get_name())
print(flower.get_color())
print(flower.get_price()) 

flower.set_name("роза")
flower.set_color("красный")
flower.set_price(200) 

flower.show_info()



#Задача 2

class Branch: 
     def __init__(self, name, employees):
        self._name = name 
        self._employees = employees 

     #Getter
     def get_employees(self):
          return self._employees

     #Setter
     def set_employees(self, employees):
          if employees > 0:
               self._employees = employees
          else:
               print("Ошибка!")


branch = Branch("Бишкек", 20)
print(branch.get_employees())
branch.set_employees(33)
print(branch.get_employees())



#Задача 3

class User:
     def __init__(self, name, age):
         self.__name = name 
         self.__age = age 

#Getter 
def get_age(self):
     return self.__age

#Setter
def set_age(self, age):
     if age >= 20:
          self.__age = age 
     else: 
          print("Возраст должен быть не менее 20!")

user = User("Aelita", 20)
print(user.get_age())
user.set_age(30)
print(user.get_age())
user.set_age(10)

