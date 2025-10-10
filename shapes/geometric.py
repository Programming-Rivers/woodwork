
import math
from typing import List, Tuple

def pentagon(x: float, y: float, z: float, radius: float) -> List[Tuple[float, float, float]]:
    num_sides = 5
    angle_increment = 2 * math.pi / num_sides
    return [
        (x + radius * math.cos(i * angle_increment),
         y + radius * math.sin(i * angle_increment),
         z)
        for i in range(num_sides)
    ]
