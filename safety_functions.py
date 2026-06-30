from constants import *

def check_height(height):

    if height <= max_bench_height:
        return "Safe"

    else:
        return "Height Warning"



def check_slope(slope):

    if slope <= max_slope:
        return "Safe"

    else:
        return "Slope Warning"



def final_status(height, slope):

    height_check = check_height(height)
    slope_check = check_slope(slope)

    if height_check == "Safe" and slope_check == "Safe":
        return "Operationally Safe"

    else:
        return "Needs Review"