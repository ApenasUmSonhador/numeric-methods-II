class Diff:
    def __init__(self, fun, order, delta):
        if order < 1:
            raise ValueError("Order must be greater than or equal to 1.")
        self.fun = fun
        self.order = order
        self.delta = delta

    def foward(self, x, order=None):
        if order is None:
            order = self.order
        if order == 0:
            return self.fun.execute()
        if order == 1:
            return (self.fun.execute(x + self.delta) - self.fun.execute(x)) / self.delta
        else:
            return (self.foward(x + self.delta, order-1) - self.foward(x, order-1)) / self.delta
        
    def backward(self, x, order=None):
        if order is None:
            order = self.order
        if order == 0:
            return self.fun.execute(x)
        if order == 1:
            return (self.fun.execute(x) - self.fun.execute(x - self.delta)) / self.delta
        else:
            return (self.backward(x, order-1) - self.backward(x - self.delta, order-1)) / self.delta
        
    def central(self, x, order=None):
        if order is None:
            order = self.order
        if order == 0:
            return self.fun.execute(x)
        if order == 1:
            return (self.fun.execute(x + self.delta) - self.fun.execute(x - self.delta)) / (2 * self.delta)
        else:
            return (self.central(x + self.delta, order-1) - self.central(x - self.delta, order-1)) / (2 * self.delta)