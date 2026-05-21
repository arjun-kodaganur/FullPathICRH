from dataclasses import dataclass
import numpy as np

@dataclass
class parameters:
    R0: float
    B0: float
    m: float
    q: float
    a: float
    n_phi: int
    w_em: float 
    q_safetyfactor: int
    E0 :float
    ne :int
    me : float
    qe : float
    eps_0 : float
    c: float
    Ip : float
    mu_0 : float
    t: float = None
    B: float = None
    B_theta: float = None
    B_tor: float = None
    B_pol: float = None
    wp_square: float = None
    w_cyc: float = None
    K : float = None
    delT: float = None
    Vperp: float = None
    Vpara: float = None
    initial_phase: float = None
    r_present: np.ndarray = None

    V: np.ndarray = None
    r: np.ndarray = None
    time_axis:np.ndarray = None
    V_magnitude: np.ndarray = None

    