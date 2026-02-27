#Python Polymorphism artinya berarti "banyak bentuk" dan dalam pemograman,ini merujuk pada metode/fungsi/oprator dengan nama yang sama yg dapat dieksekusi pada banyak objek atau kelas

#Salah satu contoh fungsi Python yang dapat digunakan pada berbagai objek adalah len()fungsi `new`.
#Untuk string, fungsi len()ini mengembalikan jumlah karakter
x = "Hello World!"

print(len(x))

#Tuple
#Untuk tuple, fungsi len()ini mengembalikan jumlah item dalam tuple:
mytuple = ("apple", "banana", "cherry")

print(len(mytuple))

#Dictionary
#untuk dictione fungsi len()ini mengembalikan jumlah pasangan kunci/nilai dalam dictionary
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}

print(len(thisdict))

#class polimorfisme
"""
Polimorfisme sering digunakan dalam metode Kelas, di mana kita dapat memiliki beberapa kelas dengan nama metode yang sama.
Sebagai contoh, anggaplah kita memiliki tiga kelas: Car, Boat, dan Plane, dan semuanya memiliki metode yang disebut move()
"""
#CONTOH
#Kelas-kelas berbeda dengan metode yang sama

class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()

#Note= Perhatikan perulangan for di bagian akhir. Karena polimorfisme, kita dapat menjalankan metode yang sama untuk ketiga kelas tersebut.

#Inheritance Class Polymorphism(Polimorfisme Kelas Pewarisan)
"""
Bagaimana dengan kelas yang memiliki kelas turunan dengan nama yang sama? Bisakah kita menggunakan polimorfisme di sana?
Ya. Jika kita menggunakan contoh di atas dan membuat kelas induk bernama Vehicle, dan membuat Car, Boat, Plane kelas anak dari Vehicle, kelas anak mewarisi Vehiclemetode-metode tersebut, tetapi dapat menimpanya:
"""
#Contoh
#Buat kelas bernama Vehicledan jadikan 'Car', 'Boat', 'Plane' kelas turunan dari 'Vehicle':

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

"""
Kelas turunan mewarisi properti dan metode dari kelas induk.

Pada contoh di atas, Anda dapat melihat bahwa Carkelas tersebut kosong, tetapi mewarisi brand, model, dan move()dari Vehicle.

Kelas Boatdan Planejuga mewarisi brand, model, dan move()dari Vehicle, tetapi keduanya menimpa move()metode tersebut.

Karena adanya polimorfisme, kita dapat menjalankan metode yang sama untuk semua kelas.

"""