from __future__ import annotations
from  .flight_planner import FlightPlanner, Mode
from ..my_math import Point, CalcDirection2D, CalcDistance2D, CreateLinearFunction, OppositeAngle
from ..simulink_connect import Connector, SimulinkConnect
class FlightController(Connector):
    def __init__(self, planner:FlightPlanner):
        self.planner = planner
        self._current_point = None
        self._speed_function = None
        self.last_h = 0
        self.last_tetha = 0
        self.const = 0
        self._current_state = self.planner._current_state
        self.land_speed_method = CreateLinearFunction(Point(1000,-100),Point(10,-2))
        self.back_speed_method = CreateLinearFunction(Point(100, -50),Point(1,0))
        print(f"Limits: {self.planner._db._limits._max_ang} deg, {self.planner._db._limits._max_speed} m/s")
    def _GetHorizontalSpeed(d):
        max_v = 3
        min_v = 0.5
        f = CreateLinearFunction(Point(10, max_v),Point(1,min_v))
        res = f(d)
        return  max(min(res, max_v), min_v) 
    def _UpdateCurrentPoint(self,current_pos:Point,speed):
        if self._current_point is not None:
            self._current_point = self.planner.GetNewPoint()
            self._current_state = self.planner._current_state
            if self._current_point is not None:
                print(f"New Point from db: {self._current_point._x},{self._current_point._y}, speed: {self._current_point._speed}")
                distance = CalcDistance2D(current_pos, Point(self._current_point._x,self._current_point._y))
                self._speed_function = CreateLinearFunction(Point(distance,speed),Point(0,self._current_point._speed))
        else:
            self._current_point = self.planner.GetNewPoint()
            self._current_state = self.planner._current_state
            print(f"Start: {self._current_point._x},{self._current_point._y}, speed: {self._current_point._speed}")
            distance = CalcDistance2D(current_pos, Point(self._current_point._x,self._current_point._y))
            self._speed_function = CreateLinearFunction(Point(distance,self._current_point._speed),Point(0,self._current_point._speed))
        
    def UpdateControls(self, current_pos:Point, speed):
        if self._current_point is None and self._current_state == Mode.Starting:
            self._UpdateCurrentPoint(current_pos,speed)

        new_direction = 0

        if(self._current_state == Mode.Starting):
            new_direction = CalcDirection2D(current_pos,Point(self._current_point._x,self._current_point._y))
            if new_direction < -self.planner._db._limits._max_ang or new_direction > self.planner._db._limits._max_ang:
                print(f"New point!! Current position: {current_pos._x},{current_pos._y}")
                self._UpdateCurrentPoint(current_pos,speed)
                if self._current_point is not None:
                    new_direction = CalcDirection2D(current_pos,Point(self._current_point._x,self._current_point._y))
                else:
                    return 0,0

        distance = CalcDistance2D(current_pos,Point(self._current_point._x,self._current_point._y))
        new_speed = self._speed_function(distance)

        return new_direction, new_speed
    def Update(self, controller:SimulinkConnect):
        x = controller.GetLastValue("x")
        h = controller.GetLastValue("h")
        v = controller.GetLastValue("v")
        c_tetha = controller.GetLastValue("THETA")
        speed_tetha = controller.GetLastValue("Tetha_Speed")

        if self._current_state == Mode.Starting:
            tetha,speed = self.UpdateControls(Point(x,h),v)
            controller.setValue("tetha",tetha)
            controller.setValue("speed",speed)
            self.const = round(OppositeAngle(speed_tetha)*100)/100
        else :
            speed = -100
            tetha = 0
            c_tetha = controller.GetLastValue("THETA")
            
            if (v > -2 and v < 10) and abs(c_tetha - self.const) < 4 and self._current_state == Mode.Landing:
                self._current_state = Mode.Landing2
                
            elif (abs(self.planner._db._landing_points[0]._x-x) < 300 and v < 0)  and self._current_state == Mode.Landing2:
                c_tetha = CalcDirection2D(Point(x,h),Point(0,0))
                if(c_tetha < 0 and speed_tetha < 0) or (c_tetha > 0 and speed_tetha > 0):
                    self._current_state = Mode.Landing3
            elif abs(self.planner._db._landing_points[0]._x-x) < 100  and self._current_state == Mode.Landing3:
                    self._current_state = Mode.Landing4
            elif h < 500 and self._current_state == Mode.Landing4:
                 self._current_state = Mode.Landing5

            if self._current_state == Mode.Landing:
                tetha = self.const
                speed = 10
            elif self._current_state == Mode.Landing2:
                tetha = CalcDirection2D(Point(x,h),Point(self.planner._db._landing_points[0]._x,200))
                speed = 30
            elif self._current_state == Mode.Landing3:
                speed = min(self.back_speed_method(abs(x)),-0.1)
                tetha = round(OppositeAngle(speed_tetha)*100)/100
            elif self._current_state == Mode.Landing4:
                if controller.GetLastValue("h_speed") > 0:
                    tetha = round(OppositeAngle(speed_tetha)*100)/100
                    speed = min(max(self.land_speed_method(h),-0.5),-50)
                    if(tetha < -10 or tetha > 10):
                        speed = 0
                else:
                    if abs(self.planner._db._landing_points[0]._x-x) > 0.5 and abs(controller.GetLastValue("x_speed")) < FlightController._GetHorizontalSpeed(abs(self.planner._db._landing_points[0]._x-x)):
                        tetha = CalcDirection2D(Point(x,h),Point(self.planner._db._landing_points[0]._x,500))
                        tetha = round(OppositeAngle(tetha)*100)/100
                        tetha = min(max(tetha, -2), 2)
                        tetha = tetha*-1
                    else:
                        tetha = round(OppositeAngle(speed_tetha)*100)/100
                        if(tetha < -1 or tetha > 1):
                            speed = -10
                    speed = min(max(self.land_speed_method(h),-20),-0.5)
            elif self._current_state == Mode.Landing5:
                    if abs(self.planner._db._landing_points[0]._x-x) > 0.05 and abs(controller.GetLastValue("x_speed")) < 0.3:
                        tetha = CalcDirection2D(Point(x,h),Point(self.planner._db._landing_points[0]._x,h))
                        tetha = round(OppositeAngle(tetha)*100)/100
                        tetha = min(max(tetha, -0.1), 0.1)
                        tetha = tetha*-1
                    else:
                        tetha = round(OppositeAngle(speed_tetha)*100)/100
                        if(tetha < -1 or tetha > 1):
                            speed = -10
                    speed = min(max(self.land_speed_method(h),-20),-0.5)
            print(f"mode: {self._current_state} x:{round(x*100)/100} m, h: {round(h*100)/100} m Tetha: {round(c_tetha*100)/100}, Tetha_Speed vector: {round(speed_tetha*100)/100}, calc_ang: {round(OppositeAngle(speed_tetha)*100)/100} Speed: {round(v*100)/100}, set value: {round(speed*100)/100}")
            controller.setValue("tetha",tetha)
            controller.setValue("speed",speed)

            self.last_h = h