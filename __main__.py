import math
import Diff
from Fun import Fun
def main():
    # Create a Fun object
    fun = Fun(math.pi/4)
    # Create a Diff object
    diff = Diff.Diff(fun, order=1, delta=1e-5)
    # Compute the derivative of sin at π/4
    # Foward difference
    print("The derivative of sin at pi/4 is", diff.foward(math.pi/4))
    # Backward difference
    print("The derivative of sin at pi/4 is", diff.backward(math.pi/4))
    # Central difference
    print("The derivative of sin at pi/4 is", diff.central(math.pi/4))

if __name__ == "__main__":
    main()