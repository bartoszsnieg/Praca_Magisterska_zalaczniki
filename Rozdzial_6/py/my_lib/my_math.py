from __future__ import annotations
import math

class Point:
    def __init__(self,x,y):
        self._x = x
        self._y = y

class Point3D(Point):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self._z = z

class LinearFunction:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def __call__(self, x):
        return (self.a*x) + self.b

def CreateLinearFunction(point_a:Point, point_b:Point):
    a = (point_b._y - point_a._y) / (point_b._x - point_a._x)
    b = point_a._y - a * point_a._x
    return LinearFunction(a,b)

def CalcDistance2D(point_a:Point, point_b: Point) -> float:
    return math.sqrt(math.pow(point_b._x-point_a._x,2)+math.pow(point_b._y-point_a._y,2))

def CalcDirection2D(point_a:Point, point_b:Point):
    v = [point_b._x-point_a._x, point_b._y - point_a._y]
    temp = math.atan2(v[1],v[0])
    val = (math.degrees(temp)-90)*(-1.0)
    if val > 180:
        return (360.0 - val)*(-1.0)
    else:
        return val
    
def OppositeAngle(angle):
    opp = angle + 180
    # normalizacja do [-180,180]
    if opp > 180:
        opp -= 360
    elif opp <= -180:
        opp += 360
    return opp
def CalcDirection3D(point_a:Point3D, point_b:Point3D):
    v = [point_b._x-point_a._x, point_b._y - point_a._y, point_b._z - point_a._z]
    temp1 = math.atan2(v[2],v[1])
    temp2 = math.atan2(v[3],math.sqrt(math.pow(v[1])+math.pow(v[2])))
    return math.degrees(temp1), math.degrees(temp2)