"""Cartesian animation track extrapolation. Coordinates must share a unit."""
from math import dist, isfinite


def predict(history, horizons, residual=0.0):
    """Use a constant-velocity prior plus a bounded acceleration correction."""
    if len(history) < 3 or not 0 <= residual <= 1:
        raise ValueError("Supply three or more observations and a residual weight in [0,1]")
    dim = len(history[0][1])
    if dim not in (2,3):
        raise ValueError("Only planar and spatial coordinates are supported")
    prev = None
    for t,p in history:
        if len(p) != dim or not all(map(isfinite,(t,*p))) or (prev is not None and t <= prev):
            raise ValueError("Invalid coordinate, time order or dimension")
        prev = t
    if not horizons or any(h <= 0 or not isfinite(h) for h in horizons):
        raise ValueError("Use finite positive offsets")
    (t0,a),(t1,b),(t2,c) = history[-3:]
    v = [(z-y)/(t2-t1) for y,z in zip(b,c)]
    u = [(y-x)/(t1-t0) for x,y in zip(a,b)]
    acc = [2*(j-i)/(t2-t0) for i,j in zip(u,v)]
    return [tuple(z+s*h+residual*q*h*(t2-t1+h)/2 for z,s,q in zip(c,v,acc))
            for h in horizons]


def score(predicted, observed):
    if not observed or len(predicted) != len(observed):
        raise ValueError("Expected aligned nonempty paths")
    errors = [dist(p,q) for p,q in zip(predicted,observed)]
    if not all(map(isfinite,errors)):
        raise ValueError("Invalid observation")
    return dict(average=sum(errors)/len(errors),final=errors[-1])


def curve(t):
    return 2*t,t*t,0.5*t*t+t


def demo():
    for dim in (2,3):
        for weight in (0,0.5,1):
            history = [(i,curve(i)[:dim]) for i in range(5)]
            truth = [curve(i)[:dim] for i in (5,6,7)]
            prediction = predict(history,[1,2,3],weight)
            print(dim,weight,score(prediction,truth))


if __name__ == "__main__":
    demo()
