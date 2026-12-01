from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self,id,name,sal):
        self.id=id
        self.name=name
        self.sal=sal
    def getId(self):
        return self.id
    def setId(self,newId):
        self.id=newId
    
    def getName(self):
        return self.name
    def setName(self,newname):
        self.name=newname
    
    def getSal(self):
        return self.sal
    def setSal(self,newsal):
        self.sal=newsal
    
    def __str__(self):
        return f"Id={self.id} Name={self.name} Sal={self.sal}"
    
    @abstractmethod
    def calSal(self):
        pass
        