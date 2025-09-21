from __future__ import annotations
import json
from enum import Enum
from ..my_math import Point, Point3D

class FlightPoint:
    def __init__(self, x, y,speed):
        self._x = x
        self._y = y
        self._speed = speed
    def isEqual(a: FlightPoint,b:FlightPoint):
        return a._x == b._x and a._y==b._y and a._speed == b._speed
class FlightLimits:
    def __init__(self,max_speed,max_ang):
        self._max_speed = max_speed
        self._max_ang = max_ang
class FlightDb:
    def __init__(self):
        self._starting_points:list[FlightPoint] = []
        self._landing_points:list[FlightPoint] = []
        self._limits = FlightLimits(0,0)

class Mode(Enum):
    Init = 1
    Starting = 2,
    Landing = 3,
    Landing2 = 4,
    Landing3 = 5,
    Landing4 = 6,
    Landing5 = 7,
class FlightPlanner:
    def __init__(self, path):
        self._db = FlightDb()
        self._current_state = Mode.Starting
        self._current_index = -1
        self._LoadJson(path)

    def _LoadJson(self,path):
        with open(path, 'r') as file:
            data = json.load(file)
            if("Starting" in data):
                self._LoadStartingPoints(data["Starting"])
            if("Landing" in data):
                self._LoadLandingPoints(data["Landing"])
            self._db._limits = FlightLimits(data["Limits"]["max_speed"], data["Limits"]["max_ang"])

    def _LoadStartingPoints(self, json_obj):
        for item in json_obj:
            self._db._starting_points.append(FlightPoint(item["x"],item["y"],item["speed"]))

    def _LoadLandingPoints(self, json_obj):
        for item in json_obj:
            self._db._landing_points.append(FlightPoint(item["x"],item["y"],item["speed"]))
    
    def GetNewPoint(self)->FlightPoint:
        if self._current_state == Mode.Starting:
            if (len(self._db._starting_points) > self._current_index+1):
                self._current_index+=1
                return self._db._starting_points[self._current_index]
            else:
                self._current_state = Mode.Landing
                print("New Mode -> Landing")
                if len(self._db._landing_points) != 0:
                    self._current_index = 0
                    return self._db._landing_points[self._current_index]
                else:
                    return None

        elif self._current_state == Mode.Landing:
            if len(self._db._landing_points) != 0:
                if (len(self._db._landing_points) > self._current_index+1):
                    self._current_index += 1
                    return self._db._landing_points[self._current_index]
                else:
                    return self._db._landing_points[-1]
            else:
                return None

    def DbDump(self):
        x = [0]
        y = [0]
        for item in self._db._starting_points:
            x.append(item._x)
            y.append(item._y)
        for item in self._db._landing_points:
            x.append(item._x)
            y.append(item._y)
        return x, y