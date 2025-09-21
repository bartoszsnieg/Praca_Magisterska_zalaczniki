from __future__ import annotations
from  .flight_planner import FlightPlanner, Mode
from ..my_math import Point, CalcDirection2D, CalcDistance2D, CreateLinearFunction, OppositeAngle
from ..simulink_connect import Connector, SimulinkConnect
import math
class FlightController2(Connector):
    def __init__(self, planner:FlightPlanner):
        self.planner = planner
        self._current_point = None
        self._speed_function = None
        self.last_h = 0
        self.last_tetha = 0
        self._current_state = self.planner._current_state
        self.land_speed_method = CreateLinearFunction(Point(1000,-100),Point(10,-2))
        print(f"Limits: {self.planner._db._limits._max_ang} deg, {self.planner._db._limits._max_speed} m/s")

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
        else :
            speed = -100
            if h < 500:
                speed = min(self.land_speed_method(h),-1)
            tetha = 0
            c_tetha = controller.GetLastValue("THETA")
            
            if controller.GetLastValue("h_speed") < -15 and self._current_state == Mode.Landing:
                self._current_state = Mode.Landing2
            elif h < 100 and self._current_state == Mode.Landing2:
                self._current_state = Mode.Landing3

            if self._current_state == Mode.Landing:
                tetha = round(speed_tetha*100)/100
            elif self._current_state == Mode.Landing2:
                speed_tetha = controller.GetLastValue("Tetha_Speed")
                print(f"Tetha: {round(c_tetha*100)/100}, Tetha_Speed vector: {round(speed_tetha*100)/100}, calc_ang: {round(OppositeAngle(speed_tetha)*100)/100}")
                tetha = round(OppositeAngle(speed_tetha)*100)/100
            elif self._current_state == Mode.Landing3:
                print(f"h: {round(h*100)/100}m")
                tetha = 0

            controller.setValue("tetha",tetha)
            controller.setValue("speed",speed)

            self.last_h = h