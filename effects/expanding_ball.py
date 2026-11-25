"""Expanding-ball light effect.

The effect lights each LED with a brightness that falls off exponentially
with its distance from an origin point. Rendering a sequence of these
effects with a weakening falloff makes the lit ball appear to grow.
"""

import math


def make_expanding_ball_effect(origin: list[float], falloff: float):
    """Return an effect function that lights LEDs around ``origin``.

    Arguments:
    origin -- (x, y, z) center of the ball, in the same units as the LED
              positions.
    falloff -- exponent per unit of distance (positions / 100). Negative
               values make LEDs dimmer the further they are from the origin.
    """
    # Unpack once and use plain Python floats: numpy scalar arithmetic is
    # much slower than float arithmetic for single values.
    origin_x, origin_y, origin_z = (float(c) for c in origin)
    falloff = float(falloff)
    max_color = (0, 255, 255, 0)

    def color_at(position: tuple[float, float, float]) -> tuple[int, int, int, int]:
        """Return the (r, g, b, w) color for an LED at ``position``."""
        dx = (origin_x - position[0]) / 100
        dy = (origin_y - position[1]) / 100
        dz = (origin_z - position[2]) / 100

        distance = math.sqrt(dx * dx + dy * dy + dz * dz)
        # Red is always 0; green, blue and white share one level.
        level = 2 ** (falloff * distance)
        return int(max_color[0] * level), int(max_color[1] * level), int(max_color[2] * level), int(max_color[3] * level)
    return color_at
