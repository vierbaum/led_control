"""Play an expanding-ball light effect on every configured LED strip.

The effect lights each LED with a brightness that falls off exponentially
with its distance from an origin point. Over the animation the falloff
gets weaker, so the lit ball appears to grow. The script prints how long
the animation took.
"""

import importer
from pathlib import Path
from datetime import datetime
import numpy as np

from effects.expanding_ball import make_expanding_ball_effect

strip_importer = importer.Importer(Path("positions") / "strips.json")
strips = strip_importer.import_strips()


frames = [
    make_expanding_ball_effect([200, 210, 20], falloff)
    for falloff in np.arange(-5, -.01, .01)
]
print("Start")
start_time = datetime.now()
for frame in frames:
    for strip in strips:
        #strip.fill(0, 255, 255, 100)

        strip.effect(frame)
        strip.show()
print(datetime.now() - start_time)
