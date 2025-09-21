from my_lib.simulink_connect import Connector, SimulinkConnect
import matplotlib.pyplot as plt
from my_lib.controllers.flight_controller2 import FlightController2
from my_lib.controllers.flight_controller import FlightController
from my_lib.controllers.flight_planner import FlightPlanner

planner = FlightPlanner("flight_plan.json")
# controller = FlightController2(planner)
controller = FlightController(planner)

plant = SimulinkConnect(modelName="model_3dof")
plant._connector_list.append(controller)
g = 9.81
m = 43.334
plant.CreateConstatnVariable("Ft",500.0)
plant.CreateConstatnVariable("Fg",g*m)
plant.connectToMatlab()
plant.simulate()
x,y = planner.DbDump()
plt.figure()
plt.plot(plant.GetValue("x"),plant.GetValue("h"), label="Rzeczywista pozycja rakiety")
plt.scatter(x,y, marker="o", color="r", label="Zadane punkty trajektori")
plt.ylabel("h [m]")
plt.xlabel("x [m]")
plt.title("Pozycja rakiety")
plt.grid(True)
plt.legend()


plt.figure()
plt.plot(plant.GetValue("time"),plant.GetValue("h"), label="Rzeczywista pozycja rakiety")
plt.ylabel("h [m]")
plt.xlabel("Czas [s]")
plt.title("Wysokość rakiety")
plt.grid(True)
plt.legend()

plt.figure()
plt.plot(plant.GetValue("time"),plant.GetValue("v"), label="Prędkość rakiety")
plt.plot(plant.GetValue("time"),plant.GetValue("u_speed"), label="Zadana prędkość rakiety")
plt.ylabel("Prędkość [m/s]")
plt.xlabel("Czas [s]")
plt.title("Prędkość rakiety")
plt.grid(True)
plt.legend()

plt.figure()
plt.plot(plant.GetValue("time"),plant.GetValue("THETA"), label="Kąt rakiety")
plt.plot(plant.GetValue("time"),plant.GetValue("u_tetha"), label="Zadany kąt rakiety")
plt.plot(plant.GetValue("time"),plant.GetValue("Tetha_Speed"), label="kąt wektora prędkości")
plt.ylabel("Tetha [deg]")
plt.xlabel("Czas [s]")
plt.title("Kąt rakiety")
plt.grid(True)
plt.legend()

plant.disconnect()
plt.pause(0.1)
plt.show()