"""Operators"""

print(3+4)
print(3-4)
print(3*4)
print(3%4)
print(3/4)
print(3**4)
print(3//4)

"""Strings"""

print("Antonio")
print("Lay")
print("Thailand")
print("I am enjoying 30 days of Python")

"""Data Types"""

print(type(10))
print(type(10.5))
print(type(3.14))
print(type(4-4j))
print(type(['Antonio', 'Python', 'Indonesia']))
print(type('Antonio'))


#Processing math problem
# Find an Euclidean distance between (2, 3) and (10, 8)

# 1st: Using math
import math

    #define the points
point1 = (2, 3)
point2 = (10, 8)

    #calculate distance
distance = math.sqrt((point2[0]-point1[0])**2 + (point2[1]-point1[1])**2 )

print(f"The distance is {distance}")

#============================================#

# 2nd: Using math.dist() Python 3.8+
import math
    #define the points
point1 = (2, 3)
point2 = (10, 8)

    #direct calculation
distance = math.dist(point1, point2)

print(f"The distance is {distance}")


# 3rd: Using numpy (datascience)
import numpy as np
    #define the points
point1 = np.array([2, 3])
point2 = np.array([10, 8])

    #calculate Euclidean distanceK
distance = np.linalg.norm(point2 - point1)

print(f'The distance is {distance}')