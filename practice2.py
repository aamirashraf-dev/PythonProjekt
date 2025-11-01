# with open("practi.txt", "r") as fil:
#     content = fil.read()
#     new_content = content.replace("java", "python")
#     print(new_content)
#     with open("practi.txt", "w") as fil:
#         fil.write(new_content)
        
# def check_word_in_file():
#     word = "learning"
#     with open("practi.txt", "r") as fil:
#         content = fil.read()
#         if(content.find(word) != -1):
#             print(f"The word '{word}' is present in the file.") 
#         else:
#             print(f"The word '{word}' is not present in the file.")

# def check_for_line():
#     word = "world"
#     content = True
#     line_number = 1
#     with open("practi.txt", "r") as fil:
#         while content:
#             content = fil.readline()
#             if(word in content):
#                 print(f"The word '{word}' is present in line number {line_number}.")
#                 return
#             line_number += 1
#     return -1
# print("Checking for the word in the line:")
# check_for_line()
class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Move!")

class Car(Vehicle):
  pass

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  print(x.brand)
  print(x.model)
  x.move()