import numpy as np
import matplotlib.pyplot as plt

airplane = np.array([
    [ 1,  0,  0],
    [-1,  0,  0],
    [ 0,  2,  0],
    [ 0, -2,  0],
    [ 0,  0,  1],
    [ 0,  0, -1]
]).T

def draw(body):
    plt.clf()
    plt.plot(body[0], body[1], 'o-')
    plt.axis('equal')
    plt.grid(True)
    plt.pause(0.001)
