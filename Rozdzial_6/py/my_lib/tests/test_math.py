import pytest
from ..my_math import Point, Point3D, CalcDirection2D, CalcDirection3D
@pytest.mark.parametrize("p1,p2,expect_v",[
    ([0,0],[0,10],0),
    ([0,0],[0,-10],180),
    ([0,0],[10,0],90),
    ([0,0],[-10,0],-90),
    ([0,0],[10,10],45),
    ([0,0],[-10,10],-45),
    ([0,0],[10,-10],135),
    ([0,0],[-10,-10],-135)
    ])
def test_CalcDirection2D(p1, p2, expect_v):
    value = CalcDirection2D(Point(p1[0],p1[1]),Point(p2[0],p2[1]))
    assert value == expect_v

def test_CalcDirection3D():
    assert 1+2 == 3