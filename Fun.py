import math
class Fun:
    def __init__(self, x):
        self.x = x
    def execute(self, x=None):
        if x is not None:
            return math.sin(x)
        return math.sin(self.x)
        