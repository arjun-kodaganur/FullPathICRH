from data_model import parameters
from particle_pusher import BorisPusher
from initialization import initialize
from data_save import save_data
import numpy as np
import math

p = parameters(
    ne= 1e19, #Electron number density
    qe= -1.602e-19, # Charge of electron
    me= 9.109e-31, # Mass of electron
    eps_0= 8.854e-12,# Permittivity of free space
    mu_0 = 4*math.pi*1e-7,
    c = 299792458,

    R0= 3, # Major Radius
    B0= 3.5, # Magnetic field at magnetic axis
    a = 1,
    Ip= 6e6,
    m= 3.343e-27, # Mass of Deuterium ion
    q= 1.602e-19, # Charge of Deuterium ion
    n_phi= 27, # Toroidal Mode number
    w_em=167e6, # Frequency of EM Wave
    q_safetyfactor=2, # Safety Factor
    E0=10000
)

def delT_calculation(p:parameters):
    steps_per_rotation = 100
    B_max = p.B0/0.5
    w_max = p.q*B_max/p.m
    tg = (2*math.pi)/(w_max)
    p.delT = tg/steps_per_rotation


def r_present_calculator(p:parameters):
    R = np.sqrt((p.r[-1,0]**2)+(p.r[-1,1]**2))
    r = np.sqrt(((R-p.R0)**2)+(p.r[-1,2]**2))
    p.r_present = np.append(p.r[-1], [R, r])

delT_calculation(p)

initialize(p)

for i in range(200000):
        r_present_calculator(p)
        BorisPusher(p)
        p.t += p.delT
        p.time_axis = np.vstack([p.time_axis,[p.t]])

p.V_magnitude = np.sqrt(p.V[:,0]**2 + p.V[:,1]**2 + p.V[:,2]**2)   
p.V_magnitude = p.V_magnitude.reshape(-1,1)     

save_data(p)