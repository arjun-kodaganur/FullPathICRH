from data_model import parameters
import numpy as np
import math

def B_field_calculator(p:parameters):
    p.B_theta = ((p.r_present[4]*p.B0)/(p.r_present[3]*p.q_safetyfactor))*(p.R0/p.r_present[3]) 
    
    Bx_pol = -(((p.B0)/(p.r_present[3]*p.q_safetyfactor))*(p.R0/p.r_present[3])*((p.r_present[2]*p.r_present[0])/(p.r_present[3])))
    By_pol = -(((p.B0)/(p.r_present[3]*p.q_safetyfactor))*(p.R0/p.r_present[3])*((p.r_present[2]*p.r_present[1])/(p.r_present[3])))
    Bz_pol = (((p.B0)/(p.r_present[3]*p.q_safetyfactor))*(p.R0/p.r_present[3])*(p.r_present[3]-p.R0))

    Bx_tor = -((p.B0*p.R0*p.r_present[1])/(p.r_present[3]**2))
    By_tor = ((p.B0*p.R0*p.r_present[0])/(p.r_present[3]**2))
    Bz_tor = 0

    mask = (p.r_present[4] <= p.a).astype(float)
    
    p.B_tor = np.sqrt((Bx_tor**2)+(By_tor**2)+(Bz_tor**2))
    p.B_pol = np.sqrt((Bx_pol**2)+(By_pol**2)+(Bz_pol**2))

    Bx = Bx_tor+mask*Bx_pol
    By = By_tor+mask*By_pol
    Bz = Bz_tor+mask*Bz_pol

    p.B = np.sqrt((Bx**2)+(By**2)+(Bz**2))
    
    return np.array([Bx, By, Bz])

def E_field_calculator(p:parameters):
    #p.w_cyc = (p.qe*p.B)/p.me
    #k_perp = -np.abs(np.sqrt(((p.w_em/p.c)**2)-((p.wp_square/(p.c**2))*(((p.w_em**2)-(p.wp_square))/((p.w_em**2)-(p.wp_square)-(p.w_cyc**2)))))) Extra-ordnary wave dont propagate
    Va = 1e7
    Cs = 1e6
    k_perp = -np.abs(np.sqrt((p.w_em**2)/((Va**2)+(Cs**2))))
    phi = (k_perp*(p.r_present[3])) + (p.n_phi*np.arctan2(p.r_present[1],p.r_present[0])) - (p.w_em*p.t)
    
    Ex = p.E0*(p.r_present[0]/p.r_present[3])*np.cos(phi)
    Ey = p.E0*(p.r_present[1]/p.r_present[3])*np.cos(phi)
    Ez = -p.E0*np.sin(phi)

    return np.array([Ex, Ey, Ez])