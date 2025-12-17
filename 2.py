# входные данные x, y, z
# входные данные t

from math import cos, sin, pi

x, y, z = map(int, input().split())
t = (2*cos(x-pi/66))/(0.5+sin(y)**2)*(1+z**2/(3-z**2/5))
print(t)