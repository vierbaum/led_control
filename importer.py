"""Build LED strips from a JSON strip configuration file.

The configuration lists each strip's positions CSV, GPIO pin and LED type.
Positions CSV paths are relative to the configuration file's directory.
"""

from pathlib import Path
import json
import led
import pandas as pd


class Importer:
    """Loads and sets up the LED strips described in a configuration file."""

    def __init__(self, config_path: Path):
        """Remember the path of the JSON strip configuration file."""
        self.config_path = config_path

    def import_strips(self):
        """Create and configure one ``led.Strip`` per configured strip.

        LED positions are read from each strip's CSV and ordered by LED id.
        Return the strips in the order they appear in the configuration.
        """
        with open(self.config_path) as config_file:
            config = json.load(config_file)

        strips = []
        for strip_config in config["strips"]:
            led_coords = pd.read_csv(self.config_path.parent / strip_config["positions_csv"])
            led_coords = led_coords.sort_values("id")

            led_positions = zip(led_coords["x"], led_coords["y"], led_coords["z"])

            strip = led.Strip(
                list(led_positions)
            )

            strip.setup(strip_config["led_type"], strip_config["gpio_pin"])
            strips.append(strip)

        return strips
