import math

def solve_quadritic(a, b, c):
 d = (b**2) - (4*a*c)

 if d > 0:
  root1 = (-b + math.sqrt(d)) / (2*a)
  root2 = (-b - math.sqrt(d)) / (2*a)
  return f"two real roots: {root1} and {root2}"
 elif d == 0:
  root = -b / (2*a)
  return f"one real root:{root}"
 else:
   return "complex roots (no real solution)"

print(solve_quadritic(1, -5, 6))
