from constants import *
import math


def charge_mass(height):

    # explosive column length
    charge_length = height * charge_length_factor

    # cylindrical hole volume × explosive density
    charge = (math.pi / 4) * (hole_diameter ** 2) * charge_length * anfo_density

    return charge



def powder_factor(charge, volume):

    # kg explosive per cubic meter rock
    pf = charge / volume

    return pf



def fragmentation_size(volume, charge):

    # simplified Kuz-Ram style estimate
    x50 = ((volume / charge) ** 0.8) * 20

    return x50