from math import sqrt

class Point:
    def __init__(self, x, y):
        self.x=x
        self.y=y

    def equality(self):
        return self.x==self.y
    
    def string_representation(self):
        return f"Point:{self.x},{self.y}"
    
    def euclidian_distance(self, beta_x, beta_y):
        return sqrt((self.x- beta_x)**2 +(self.y- beta_y)**2)

#Vectors include two point, init params were instructed to keep same  
class Vector(Point):
    def __init_(self, x, y):
        super().__init__(x,y)
    def string_representation(self):
        return f"Vector: {self.x}, {self.y}"
    # Override the + operator so that it implements vector addition, summing the x and y values and returning a new Vector.
    def new_vector(self):
       return self.x + self.y

point_1= Point(3, 5)
equality= point_1.equality()
string_representation= point_1.string_representation()
euclidian_distance= point_1.euclidian_distance(7, 8)
print(f'Equality:{equality}, string_representation:{string_representation}, euclidian_distance:{euclidian_distance}')

vector_1= Vector(3, 5)
vector_string_representation= vector_1.string_representation()
new_vector= vector_1.new_vector()
print(f' vector_string_representation:{vector_string_representation}, new_vector:{new_vector}')
