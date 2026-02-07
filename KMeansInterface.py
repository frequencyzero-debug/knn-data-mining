from abc import ABC, abstractmethod
import pandas as pd

class KMeansInterface(ABC):
    
    @abstractmethod
    def __init__(self, fileName= '', k = 0):
        pass
    @abstractmethod
    def loadData(self):
        pass

    @abstractmethod
    def initializeCentroids(self):
        pass

    @abstractmethod
    def returnKSamples(self) -> pd.DataFrame:
        pass

    @abstractmethod
    def calculateCentroids(self):
        pass

    @abstractmethod    
    def upDateCentroids(self):
        pass
    @abstractmethod
    def assign_cluster(self):
        pass

    @abstractmethod
    def calculateDistances(self):
        pass

    @abstractmethod
    def upDateOldClusterColumn(self):
        pass
    @abstractmethod
    def outputData(self):
        pass