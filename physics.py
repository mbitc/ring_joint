import math

def screw_force(torque, radius):
    """
    F = M / r
    """
    return torque / radius

def contact_pressure(force, contact_area):
    return force / contact_area

def efficiency_trapezoidal(mu, lead_angle):
    return math.tan(lead_angle) / (math.tan(lead_angle) + mu)
