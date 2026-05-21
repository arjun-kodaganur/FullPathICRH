from data_model import parameters
import numpy as np
from field_finder import E_field_calculator
from field_finder import B_field_calculator

def crossproduct(A, B):
    return np.cross(A, B)

def BorisPusher(p:parameters):
    B_vec = B_field_calculator(p)
    E_vec = E_field_calculator(p)
    
    V_minus = p.V[-1] + p.K * E_vec

    t = p.K * B_vec

    V_dash = V_minus + crossproduct(V_minus, t)
    mag_t2 = np.dot(t, t)
    s = 2 * t / (1 + mag_t2)

    V_plus = V_minus + crossproduct(V_dash, s)
    
    V_next = V_plus + p.K * E_vec

    p.V = np.vstack([p.V,V_next])

    R_next = p.r[-1] + p.delT * V_next

    p.r = np.vstack([p.r,R_next])
