import pandas as pd
import sys
from kMeansClass import kMeansClass
from pathlib import Path

def main():
    arc = len(sys.argv)
    if arc != 3:
        print("Expected command line input: python kmeans.py <k> <input_file>")
        sys.exit(1)
    #take in designated k    
    k = int(sys.argv[1])
    print(f"k is: {k}\n")
    if (k <=0):
        print("K should be a positive integer.")
        sys.exit(1)
    # take in input file name
    input_file = sys.argv[2]
    #test if file can be opened and read
    try:
        with open(input_file, 'r') as file:
            input = file.read()

    except FileNotFoundError:
        print("File not found")
        sys.exit(1)
    except IOError:
        print("File read error")
        sys.exit(1)
    #create model with input data
    kmeans = kMeansClass(input_file, k)
    
    try:
        with open(kmeans.outputFile, 'r') as file:
            output = file.read()
            print(f"output: {output}\n")
    except FileNotFoundError:
        print("Output File not found")
        sys.exit(1)
    except IOError:
        print("Output File read error")
        sys.exit(1)


main()
