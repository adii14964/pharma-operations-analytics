import math
def compute_eoq(D, S, H):
    """EOQ formula: Q* = sqrt(2*D*S/H)"""
    return math.sqrt((2*D*S)/H)
def reorder_point(mu_LT, sigma_LT, daily_demand, z=1.65):
    return mu_LT*daily_demand + z*sigma_LT*daily_demand