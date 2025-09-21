import matlab.engine
import collections.abc

class Connector:
    def Update(self, controller):
        pass

class SimulinkConnect:
    def __init__(self,modelName = 'plant'):
        
        self.modelName = modelName #The name of the Simulink Model (To be placed in the same directory as the Python Code) 
        self._constant_variable = {}
        self._connector_list = []

    def setValue(self,name, value):
        #Helper Function to set value of control action
        self.eng.set_param('{}/{}'.format(self.modelName, name),'value',str(value),nargout=0)
    def GetLastValue(self, name):
        x = self.eng.eval(f"out.{name}")
        # print(type(x))
        if(type(x) != float):
            return float(x[-1][-1])
        return x
    def GetValue(self,name):
        return self.eng.eval(f"out.{name}")
    def GetTime(self):
        return self.eng.eval("out.tout")
    def CreateConstatnVariable(self,name,value):
        self._constant_variable[name] = value
    def connectToMatlab(self):
        
        print("Starting matlab")
        self.eng = matlab.engine.start_matlab()
        
        print("Connected to Matlab")
        #Set constant Variable
        for name, value in self._constant_variable.items():
             self.eng.workspace[name] = value
        #Load the model
        self.eng.eval("model = '{}'".format(self.modelName),nargout=0)
        self.eng.eval("load_system(model)",nargout=0)

        print("Initialized Model")
        
        #Start Simulation and then Instantly pause
        self.eng.set_param(self.modelName, 'SimulationMode', 'accelerator', nargout=0)
        self.eng.set_param(self.modelName,'SimulationCommand','start','SimulationCommand','pause',nargout=0)
    
    def simulate(self):
        # Control Loop
        while(self.eng.get_param(self.modelName,'SimulationStatus') != ('stopped' or 'terminating')):
            # Call some upper method
            for connector in self._connector_list:
                connector.Update(self)
            # self.setValue("tetha", 0.05)
            #Pause the Simulation for each timestep
            self.eng.set_param(self.modelName,'SimulationCommand','continue','SimulationCommand','pause',nargout=0)


        
    def disconnect(self):
        self.eng.set_param(self.modelName,'SimulationCommand','stop',nargout=0)
        self.eng.quit()