from data_model import parameters
import numpy as np
import pandas as pd

def save_data(p:parameters):
    df = pd.DataFrame(
        np.hstack([p.time_axis,p.r,p.V,p.V_magnitude]),
        columns=["t", "x", "y", "z", "vx", "vy", "vz","abs(v)"]
    )

    df.to_csv("particlepath.csv", index=False)