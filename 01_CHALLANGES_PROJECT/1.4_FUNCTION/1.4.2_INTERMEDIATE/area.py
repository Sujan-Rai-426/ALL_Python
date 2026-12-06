def triangle_area(base, height):
    return 0.5 * base * height

def rectangle_area(length, breadth):
    return length * breadth

def square_area(length):
    return length * length

def circle_area(radius):
    pi = 3.14159
    return pi * radius * radius

print(f"Circle area: {circle_area(5)}")
print(f"Rectangle area: {rectangle_area(4, 6)}")
print(f"Triangle area: {triangle_area(10, 8)}")
print(f"Square area: {square_area(5)}")
