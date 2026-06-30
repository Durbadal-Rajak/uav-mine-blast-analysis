from constants import *


def blast_design():

    # burden calculation
    burden = burden_multiplier * hole_diameter

    # spacing calculation
    spacing = burden * spacing_factor

    return burden, spacing



def rock_volume(height, burden, spacing):

    # volume of rock broken per hole
    volume = height * burden * spacing

    return volume