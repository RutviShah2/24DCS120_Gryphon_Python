class Point:
    def __init__(self,a,b):
        self.x=a
        self.y=b
    def __add__(self,p2):
        new_x=self.x + p2.x
        new_y=self.y + p2.y
        return new_x,new_y  

p1=Point(2,3)
p2=Point(7,8)

print(p1+p2)