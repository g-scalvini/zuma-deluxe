import math

PATH_WIDTH = 50


class Path:

    def __init__(self, center_y, amplitude=60, frequency=0.01):
        self.center_y = center_y
        self.amplitude = amplitude
        self.frequency = frequency

    def get_y(self, x):
        return (
                self.center_y
                + math.sin(x * self.frequency) * self.amplitude
        )
