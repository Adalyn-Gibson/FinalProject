import numpy as np
import astropy.constants as c
import astropy.units as u

def theory_rbreak(tau, AD_break= 0.0528972):
    # https://ui.adsabs.harvard.edu/abs/2005Icar..173..342P/abstract
    # Eq. 6 and 7
    # AD_break = 0.0528972 for RZ Psc - K-type star with 0.8 L_sun
    
    beta_vals = np.array([1.5, (1.5+3)/2, 3.0])  # 1.5 to 3.0 range
    q0 = 5.0  # or 3.0
    N0 = (0.01**(q0-1.0)) * 4.0 * 10.0**(7.0*q0 - 3.0)  # Trujillo et al. 2001
    Omega = 0.022  # yr^-1
    A_belt = 1200 * (1.495979e+11)**2.0  # AU^2 --> m^2
    q = (7.0*beta_vals + 1.0) / (2.0*beta_vals + 1.0)
    r_eq = 1e6  # m, Pluto-sized
    
    r_break_vals = 1e-3 * ((N0 * Omega * tau / A_belt) * r_eq**(7.0 - 2.0*q)) ** (1.0 / (4.0 + q0 - 2.0*q))
    r_break_min, r_break_mid, r_break_max = r_break_vals
    f_min = r_break_min / AD_break
    f_mid = r_break_mid / AD_break
    f_max = r_break_max / AD_break
    
    return (r_break_min, r_break_mid, r_break_max,
            f_min, f_mid, f_max)
