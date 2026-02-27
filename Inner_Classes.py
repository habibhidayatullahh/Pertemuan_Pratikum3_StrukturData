"""
inner class adalah class di dalam class atau class didefinisikan di dalam class lain
"""
class Outer:
  def __init__(self):
    self.name = "Outer Class"

  class Inner:
    def __init__(self):
      self.name = "Inner Class"
      print(self.name)

    def display(self):
      print("This is the inner class")

outer = Outer() #membuat objek 
print(outer.name) #mencetak name di class Outer metode 

#Mengakses Kelas Dalam dari Luar
inner = outer.Inner() #membuat objek untuk inner class 
inner.display() #mencetak "This is the inner class"

#mengakses outer class dari inner class
class Outer:
  def __init__(self):
    self.name = "Emil"

  class Inner:
    def __init__(self, outer):
      self.outer = outer

    def display(self):
      print(f"Outer class name: {self.outer.name}")
"""
Jika ingin kelas dalam mengakses outer class, harus meneruskan  instance outer class sebagai parameter
"""
outer = Outer()
inner = outer.Inner(outer)
inner.display()