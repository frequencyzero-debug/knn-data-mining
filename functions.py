import pandas as pd
import random as rnd
import numpy as np
import math
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def animateClusters(snapshots, k, centroids):
        """Animate cluster assignment over iterations"""

        fig, ax = plt.subplots(figsize=(8,6))

        def update(frame):
            ax.clear()
            snapshot = snapshots[frame]
            
            # Plot each cluster
            for i in range(1, k+1):
                cluster_df = snapshot[snapshot['cluster'] == i]
                ax.scatter(cluster_df['x'], cluster_df['y'], label=f'Cluster {i}')
            
            # Plot centroids
            ax.scatter(centroids['x'], centroids['y'], color='black', marker='*', s=200, label='Centroids')

            # Formatting
            ax.set_xlabel("X Coordinate")
            ax.set_ylabel("Y Coordinate")
            ax.set_title(f"K-Means Clustering - Iteration {frame+1}")
            ax.legend()
            ax.grid(True)

        ani = animation.FuncAnimation(fig, update, frames=len(snapshots), repeat=False, interval=2000)
        plt.show()
"""
def visualizeClusters(self):
    plt.figure(figsize=(8,6))
    for i in range(1, self.k+1):
        cluster_df = self.data[self.data['cluster'] == i]
        plt.scatter(x=cluster_df['x'], y=cluster_df['y'], label=f'Cluster {i}')

        # Plot centroids
        plt.scatter(self.centroids['x'], self.centroids['y'], color='black', marker='*', s=200, label='Centroids')

        # Formatting
        plt.xlabel("X Coordinate")
        plt.ylabel("Y Coordinate")
        plt.title("K-Means Clustering Visualization")
        plt.legend()
        plt.grid(True)
    plt.show() 

    def assignCluster(self):
        print(f'assignment started')
        # Assign each data point to the nearest centroid
        MAX_ITERATIONS = 100
        iteration = 0
        repeat = True
        snapshots = [] ##
        while(repeat) and iteration < MAX_ITERATIONS:
            print(f'iteration {iteration} original df: {self.data}')
            snapshots.append(self.data.copy())

            old_clusters = self.data['cluster'].copy() # store previous clusters to compare later for convergence
            #print(f"old clusters: {old_clusters}")
            # convert dataframes to numpy arrays
            large_points = self.data[['x', 'y']].values
            small_points = self.centroids[['x', 'y']].values

            # compute Euclidean distances and stire in array with a list of distance from each centroid at the index of the self.data dataframe
            distances = np.linalg.norm(large_points[:, np.newaxis, :] - small_points, axis=2)

            # Find the index of the closest point in centriods for each row in df
            closest_indices = distances.argmin(axis=1)  # Returns the index of the closest point

            # Assign the cluster index to df
            self.data['cluster'] = self.centroids.iloc[closest_indices]['cluster'].values  # Cluster label corresponds to row index in df_small
            print(f"new df after cluster assign: {self.data}")
            repeat = not old_clusters.equals(self.data['cluster'])
            print(f"repeat: {repeat}\n")
            iteration += 1
            if repeat: self.calculateCentroids() 
            if iteration == MAX_ITERATIONS:
                print("Reached maximum iterations without convergence.")
        self.animateClusters(snapshots)
        """