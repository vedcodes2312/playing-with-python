import numpy as np
import math

def quadratic_eqn(a,b,c):
    discriminant = (b**2) - (4*a*c)
    root1 = (- b + math.sqrt(discriminant)) / 2*a
    root2 = (- b - math.sqrt(discriminant)) / 2*a
    return root1, root2

if __name__ == "__main__":
    a = np.array([1, 1, 1])
    b = np.array([-3, -2, -1])
    c = np.array([2, 1, -2])
    solutions = [quadratic_eqn(ai,bi,ci) for ai,bi,ci in zip(a,b,c)]
    print(solutions)

    
   # solutions = [quadratic_eqn(a[i], b[i], c[i]) for i in range(len(a))]
    # for i, (root1, root2) in enumerate(solutions):
    #     print(f"Equation {i+1}: Roots are {root1} and {root2}")
      


