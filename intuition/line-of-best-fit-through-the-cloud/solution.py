import numpy as np
def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    return np.sum(np.array(xs)*np.array(ys)) / np.sum(np.array(xs)**2)
