"""
Enkapsulasi adalah tentang melindungi data di dalam sebuah kelas. Artinya, data (properti) dan metode disimpan bersama dalam satu kelas, sambil mengontrol bagaimana data tersebut dapat diakses dari luar kelas. Hal ini mencegah perubahan yang tidak disengaja pada data Anda dan menyembunyikan detail internal tentang cara kerja kelas Anda.
"""

#Property privat
#membuat properti menjadi privat dengan menggunakan __awalan garis bawah ganda
class Person:
     def __init__(self, name, age):
          self.name = name
          self.__age = age #property privat bernama age, tidak dpt diakses lagsung dari luar kelas

     def get_age(self): #menggunakan metode getter untuk mengakses privat
          return self.__age #mengembalikan property 
     
     def set_age(self, age): #mengubah properti privat
          self.__age = age
          print(self.__age)
          
          
p1 = Person("Emil", 25)
print(p1.name) #print(p1.__age) tanpa metode getter kalau ini error
print(p1.get_age())
p1.set_age(30)

#Metode privat
"""
menggunakan awalan garis ganda pada nama metode, sama dengan property tadi tidak dapat diakses di luar class. Metode ini hanya dapat digunakan oleh metode lain di dalam class.
"""
class Calculator:
  def __init__(self):
    self.result = 0

  def __validate(self, num):
    if not isinstance(num, (int, float)): #jika bukan int, float return false
      return False
    return True