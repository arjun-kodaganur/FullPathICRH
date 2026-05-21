from data_model import parameters
import numpy as np
import math

def initialize(p:parameters):
    p.wp_square = (p.ne*(p.qe**2))/(p.eps_0*p.me)
    p.K = (p.q/p.m)*(p.delT/2)

    p.Vperp = 3e6
    p.initial_phase = (math.pi)/2
    p.Vpara = 1e6

    Vx0 = p.Vperp*np.cos(p.initial_phase)
    Vz0 = p.Vperp*np.sin(p.initial_phase)
    Vy0 = p.Vpara

    p.r = np.empty((0,3))
    p.r = np.vstack([p.r, [1.1*p.R0, 0, 0]])  

    p.V = np.empty((0,3))      
    p.V = np.vstack([p.V, [Vx0, Vy0, Vz0]])

    p.t = 0
    
    p.time_axis = np.empty((0,1))
    p.time_axis = np.vstack([p.time_axis, [p.t]])