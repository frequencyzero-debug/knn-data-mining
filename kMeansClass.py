import pandas as pd
import random as rnd
import numpy as np
import math
from abc import ABC, abstractmethod
from KMeansInterface import KMeansInterface

class kMeansClass(ABC):

    def __init__(self, inputFile= '', k = 0):
        self.fileName = inputFile
        self.outputFile = 'output.txt'
        self.k = k
        self.data = self.loadData()
        self.snapshots = []
        self.centroids = self.initializeCentroids()
        self.oldCluster = self.data['cluster']
        self.assignCluster()
        self.outputData()
        
    def loadData(self):
        # Load data from a CSV file into a DataFrame     
        self.data = pd.read_csv(self.fileName, delimiter='\t', header=None, names=['x', 'y'], dtype={'x': float, 'y': float})
        #create cluster column for DataFrame
        self.data['cluster'] = -1
        print(f"data loaded: {self.data}") 
        return self.data

    def initializeCentroids(self):
        # Initialize the centroids randomly
        centroids = self.returnKSamples()
        print(f"Initial centroids: {centroids}")
        return centroids

    def returnKSamples(self) -> pd.DataFrame:
        #create a dataframe of size k from k random members of input data
        temp = self.data.sample(self.k)
        # set indices to default
        temp.reset_index(drop=True)
        # add cluster column to read in data
        temp['cluster'] = range(1, self.k+1)
        return temp

    def calculateCentroids(self, id: int):
        # Calculate the new centroids values by taking the mean of all data points in each cluster
        cluster_df = self.data[self.data['cluster'] == id]
        if not cluster_df.empty:
            mu_x = cluster_df['x'].mean() # set new x value of centroid to mean of cluster
            mu_y = cluster_df['y'].mean() # set new y value of centroid to mean of cluster
            return [mu_x, mu_y]
        else:
            return [None, None]

       # print(f'centroids recalculated: , {self.centroids} with shape: {self.centroids.shape}')

    def upDateCentroids(self):
        # reset the indices
        self.centroids = self.centroids.reset_index(drop=True)
        self.centroids.index = range(1, self.k+1)
        # set the new centroid values
        for i in range(1, self.k+1):
            values = self.calculateCentroids(i)
            if values[0] is not None and values[1] is not None:
                self.centroids.loc[i, 'x'] = values[0]
                self.centroids.loc[i, 'y'] = values[1]
            else:
                print(f"Error: cannot apply None values to centroid x or y values, centroid {i} not updated")


    def assignCluster(self):
        print(f'assignment started')
        # Assign each data point to the nearest centroid
        MAX_ITERATIONS = 100
        iteration = 0
        repeat = True
        while(repeat) and iteration < MAX_ITERATIONS:
            print(f'iteration {iteration} current df: {self.data}')
            self.upDateOldCluster()  # store current cluster column to compare later for convergence
            distances = self.calculateDistances() #calculate
            self.setNewClusterId(distances)
            print(f"iteration {iteration} new df: {self.data}")
            repeat = not self.oldCluster.equals(self.data['cluster'])
            print(f"repeat: {repeat}\n")
            iteration += 1
            if repeat: self.upDateCentroids()
            if iteration == MAX_ITERATIONS:
                print("Reached max iterations without convergence.")

       # self.visualizeClusters()
    def calculateDistances(self):
        large_points = self.data[['x', 'y']].values
        small_points = self.centroids[['x', 'y']].values
         # return computation of Euclidean distances and stire in array with a list of distance from each centroid at the index of the self.data dataframe
        return np.linalg.norm(large_points[:, np.newaxis, :] - small_points, axis=2)

    def upDateOldCluster(self):
        self.oldCluster = self.data['cluster'].copy()

    def setNewClusterId(self,distances):
            # Returns the index of the closest point for each row
            closest_indices = distances.argmin(axis=1)
            # Assign the cluster index to df
            self.data['cluster'] = self.centroids.iloc[closest_indices]['cluster'].values 

    def outputData(self):
        self.data.to_csv(self.outputFile, sep='\t', index=False)
        print(f"Clustered data saved to: {self.outputFile}")
