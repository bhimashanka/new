#class Calculation:
  #  def add(self, a, b):
 #       return a + b
#
  #  def subtract(self, a, b):
 #       return a - b
#
 #   def multiply(self, a, b):
#        return a * b

def calc_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter   
length = float(input("Enter length: "))
width = float(input("Enter width: "))

area, perimeter = calc_rectangle(length, width)

print(f"Area: {area}, Perimeter: {perimeter}")