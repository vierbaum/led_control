"""Generate LED coordinates for straight strip segments and save them as CSV.

Each segment's LEDs are spaced evenly between a start and an end point.
"""

import pandas as pd
import numpy as np


class StripSegment:
    """A straight run of evenly spaced LEDs between two 3D points."""

    def __init__(
            self,
            first_led_id: int,
            start_point: np.ndarray,
            end_point: np.ndarray,
            led_count: int):
        """Describe a segment.

        Arguments:
        first_led_id -- id of the segment's first LED within the whole strip.
        start_point -- (x, y, z) position of the first LED.
        end_point -- (x, y, z) position of the last LED.
        led_count -- number of LEDs in the segment (must be at least 2).
        """
        self.first_led_id = first_led_id
        self.start_point = start_point
        self.end_point = end_point
        self.led_count = led_count

    def export(self):
        """Return a DataFrame with the id and x, y, z position of each LED."""
        spacing = (self.end_point - self.start_point) / (self.led_count - 1)
        coords = pd.DataFrame()
        coords["id"] = range(0, self.led_count)
        coords["x"] = coords["id"] * spacing[0] + self.start_point[0]
        coords["y"] = coords["id"] * spacing[1] + self.start_point[1]
        coords["z"] = coords["id"] * spacing[2] + self.start_point[2]
        coords["id"] += self.first_led_id

        return coords


strip_0_segment = StripSegment(
    0,
    np.array([0, 350, 80]),
    np.array([415, 350, 80]),
    270
)
strip_1_segment_0 = StripSegment(
    0,
    np.array([225, 8.5, 17.5]),
    np.array([225, 208, 17.5]),
    121
)
strip_1_segment_1 = StripSegment(
    121,
    np.array([227.5, 209, 17.5]),
    np.array([405, 209, 17.5]),
    109
)
strip_1_segment_2 = StripSegment(
    230,
    np.array([407, 207, 17.5]),
    np.array([405, 13, 17.5]),
    118
)

strip_1_coords = pd.concat([
    strip_1_segment_0.export(),
    strip_1_segment_1.export(),
    strip_1_segment_2.export(),
])
strip_1_coords.to_csv("s1.csv", index=False)

strip_0_segment.export().to_csv("s0.csv", index=False)
