class Motor:
    def __init__(self, torque_nm, rpm, power_w):
        self.torque = torque_nm
        self.rpm = rpm
        self.power = power_w

    def angular_velocity(self):
        return self.rpm * 2 * 3.1416 / 60
