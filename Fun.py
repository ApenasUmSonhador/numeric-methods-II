import math
class Fun:
    def __init__(self, x):
        self.x = x
    def execute(self, x=None):
        if x is None:
            x = self.x
        return math.sin(x)
        