from math import sqrt , pow
class Point:
    def __init__(self , x , y):
        self.x = x
        self.y = y
    
    def getX(self):
        return self.x
    
    def getY(self):
        return self.y
    
    def translate(self , x , y):
        self.x += x
        self.y += y
        
    @staticmethod
    def distanceTo(x1 , y1 , x2  , y2):
        return sqrt(pow(x1 -x2 , 2) + pow(y1 - y2 , 2))
    
x1 = float(input('Abscissa of point 1: '))
y1 = float(input('Ordinate of point 1: '))
x2 = float(input('Abscissa of point 2: '))
y2 = float(input('Ordinate of point 2: '))

p1 = Point(x1 , y1)
p2 = Point(x2 , y2)

print(f'Coordinates of point 1: ({p1.getX()} , {p1.getY()})')

p1.translate(5.5 , -12.5)

print(f'The new coordinates of point 1: ({p1.getX()} , {p1.getY()})')

print(f'Coordinates of point 1: ({p2.getX()} , {p2.getY()})')

print(f'Distance between the two points: {round(Point.distanceTo(p1.getX() , p1.getY() , p2.getX() , p2.getY()),2)}')