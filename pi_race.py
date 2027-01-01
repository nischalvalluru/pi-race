import math as m
import random as rd
import numpy as np
import time 
pi = m.pi

def darts(n):
    """Estimate pi from n random points."""
    k=0 # number of darts that land inside circle
    for i in range(n):
        x = rd.uniform(-1,1)
        y = rd.uniform(-1,1)
        if x**2 + y**2 <= 1: # condition to check if point landed inside circle
            k+=1
    return 4*k/n

def buffon(n, L=2, t=2):
    """Estimate pi from n needle drops."""
    k=0
    for i in range(n):
        d = rd.uniform(0,t/2)
        while True:
            x,y = rd.random(), rd.random()
            r = m.hypot(x,y)
            if 0 < r <= 1:
                break
            sin_theta = y/r
        if L/2*sin_theta >= d: # condition to check if needle landed on line
            k+=1
    return (2*L*n)/(t*k)

def leibniz(n):
    """Estimate pi from the first n terms."""
    k=0
    for i in range(n):
        j = (-1)**i / ((2*i)+1)
        k+=j
    return 4*k # approximates pi by using arctan(1) = pi/4

def machin(n):
    """Estimate pi from n terms of each arctan series."""
    def arctan(x,n):
        total = 0
        for i in range(n):
                term = (-1)**i * x**((2*i)+1) / ((2*i)+1) # arctan(x) formula
                total += term
        return total
    
    return 4*(4*(arctan(1/5,n)) - arctan(1/239,n)) # better approximation for pi than Leibniz
 
def error(repeats, n):
    """Print each method's absolute error (averaged over repeats for the random ones)."""
    # arrays of zeros, one slot for each repeat
    darts_guesses = np.zeros(repeats)
    buffon_guesses = np.zeros(repeats)

    for i in range(repeats):
        darts_guesses[i] = darts(n)
        buffon_guesses[i] = buffon(n)

    # take each guess's error first, then average, so high and low guesses don't cancel
    darts_error = np.mean(np.abs(darts_guesses - pi))
    buffon_error = np.mean(np.abs(buffon_guesses - pi))

    # these methods give the same answer everytime so we don't need to repeat
    leibniz_error = abs(leibniz(n) - pi)
    machin_error = abs(machin(n) - pi)

    print("darts:  ", darts_error)
    print("buffon: ", buffon_error)
    print("leibniz:", leibniz_error)
    print("machin: ", machin_error)

def timing(repeats, n):
    """Print the average time one call of each method takes, in seconds."""
    # a list of the functions themselves (no brackets, so they don't run yet)
    for method in [darts, buffon, leibniz, machin]:
        start = time.perf_counter() # stopwatch reading before
        for i in range(repeats):
            method(n)
        end = time.perf_counter() # stopwatch reading after

        # total time shared between the repeats = time for one call
        print(method.__name__, (end - start) / repeats)

error(100, 1000)
timing(100, 1000)