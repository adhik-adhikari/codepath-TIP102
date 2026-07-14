
"""
At the festival, there are various booths where visitors 
can collect points. Each booth has a specific number of 
points available. Use a stack to simulate the process of 
collecting points and return the total points collected after 
visiting all booths.
"""

def collect_festival_points(points):
    points = []
    total = 0

    for item in points:
        points.append(item)
    for coin in points:
        total += points[coin]
    return total

"""
Correct more simple version
"""
def collect_festival_points(points):
    total = 0
    for item in points:
        total += item
    return total



print(collect_festival_points([5, 8, 3, 10])) 
print(collect_festival_points([2, 7, 4, 6])) 
print(collect_festival_points([1, 5, 9, 2, 8])) 