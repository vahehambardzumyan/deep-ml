import math
import numpy as np 

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):

    X = np.array(features)
    w = np.array(weights)
    y = np.array(labels)

    z = X @ w + bias
    prob = 1/(1+np.exp(-z))
    mse = np.mean((prob - y)**2)
    return prob , mse