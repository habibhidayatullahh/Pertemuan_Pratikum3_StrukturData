#Python Inheritance
"""
Pewarisan memungkinkan kita untuk mendefinisikan 
sebuah kelas yang mewarisi semua metode dan properti dari kelas lain.
Parent class(Kelas induk)
adalah kelas yang diwarisi, juga disebut kelas dasar
Child class(kelas anak)
kelas yang mewarisi dari kelas lain,juga disebut kelas turunan.

"""
#kelas apapun dapat menjadi kelas induk,
#jadi sintaksnya sama seperti membuat kelas lainnya.

"""
Buat kelas bernama Person, dengan properti firstname dan ,
serta sebuah metode:lastname printname

"""
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

#Use the Person class to create an object, and then execute the printname method:

x = Person("John", "Doe")
x.printname()

#Create a Child Class(Buat Kelas Turunan)
"""
Untuk membuat kelas yang mewarisi fungsionalitas dari kelas lain, kirimkan kelas induk sebagai parameter saat membuat kelas turunan:

Contoh
Buat kelas bernama Student, yang akan mewarisi properti dan metode dari Personkelas:
"""
class Student(Person):
  pass

"""
Sekarang kelas Student memiliki properti dan metode yang sama dengan kelas Person.
Gunakan Studentkelas tersebut untuk membuat objek, lalu jalankan printnamemetodenya:
"""
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  pass

x = Student("Mike", "Olsen")
x.printname()

"""
fungsi __init__()
Fungsi ini __init__()dipanggil secara otomatis setiap kali kelas digunakan untuk membuat objek baru.
Contoh
Tambahkan __init__()fungsi ke dalam Studentkelas:
Saat Anda menambahkan __init__()fungsi tersebut, kelas turunan tidak akan lagi mewarisi __init__()fungsi dari kelas induk.
Note=__init__() Fungsi anak akan menimpa pewarisan fungsi induk __init__().
Untuk mempertahankan pewarisan fungsi induk __init__() , tambahkan panggilan ke fungsi induk __init__():
"""

class Student(Person):
  def __init__(self, fname, lname):
    Person.__init__(self, fname, lname)

#Sekarang kita telah berhasil menambahkan __init__()fungsi tersebut, dan mempertahankan pewarisan dari kelas induk, dan kita siap untuk menambahkan fungsionalitas di dalam __init__()fungsi tersebut.

#Gunakan fungsi super()
"""
Python juga memiliki super()fungsi yang akan membuat kelas
turunan mewarisi semua metode dan properti dari kelas induknya
Dengan menggunakan super()fungsi ini, Anda tidak perlu
menggunakan nama elemen induk, karena elemen tersebut akan secara otomatis mewarisi metode dan properti dari induknya.
"""
#CONTOH NAMBAHIN FUNGSI Super()
class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)

#CONTOH KLO KITA NAMBAHAIN PROPERTI BERNAMA graduationyear ke Studen class
class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)
    self.graduationyear = 2019

#Contoh jika menambahkan year parameter dan memberikan tahun yang benar saat membuat sebuah objek
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

x = Student("Mike", "Olsen", 2019)
print(x.graduationyear)

#Contoh
#Tambahkan metode bernama welcomeke dalam Studentkelas:
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

  def welcome(self):
    print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

x = Student("Mike", "Olsen", 2024)
x.welcome()
