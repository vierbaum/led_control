#!/usr/bin/env python3
"""Control addressable SK6812 (RGBW) and WS2812B (RGB) LED strips.

Wraps ``rpi_ws281x.PixelStrip`` in a ``Strip`` class that also keeps track
of the 3D position of every LED on the strip.
"""
from typing import Callable

from rpi_ws281x import PixelStrip, RGBW, Color, SK6812_STRIP_RGBW

SK6812_FREQ_HZ = 800000    # SK6812 uses 800 kHz
WS2812B_FREQ_HZ = 800000   # WS2812B uses 800 kHz
PWM_CHANNEL_1_PINS = [13, 19, 41, 45, 53]
SK6812_STRIP_TYPE = "sk6812"
WS2812B_STRIP_TYPE = "ws2812b"


class Strip:
    """An addressable LED strip with known LED positions."""

    def __init__(self, led_positions: list[tuple[float, float, float]]):
        """Create a strip; call ``setup`` before using it.

        Arguments:
        led_positions -- (x, y, z) position of each LED, in strip order.
                         The number of entries sets the number of LEDs.
        """
        self.__led_positions = led_positions
        self.__pixel_strip = None
        self.__type = None

    def __pwm_channel(self, pin: int) -> int:
        """Return the PWM channel (0 or 1) that drives the given GPIO pin."""
        return 1 if pin in PWM_CHANNEL_1_PINS else 0

    def __setup_sk6812(self, pin: int):
        """Initialize the hardware as an SK6812 RGBW strip on ``pin``."""
        self.__pixel_strip = PixelStrip(
            num=len(self.__led_positions),
            pin=pin,
            freq_hz=SK6812_FREQ_HZ,
            invert=False,
            brightness=255,
            channel=self.__pwm_channel(pin),
            strip_type=SK6812_STRIP_RGBW
        )
        self.__pixel_strip.begin()

    def __setup_ws2812b(self, pin: int):
        """Initialize the hardware as a WS2812B RGB strip on ``pin``."""
        self.__pixel_strip = PixelStrip(
            num=len(self.__led_positions),
            pin=pin,
            freq_hz=WS2812B_FREQ_HZ,
            invert=False,
            brightness=255,
            channel=self.__pwm_channel(pin),
        )
        self.__pixel_strip.begin()

    def setup(self, strip_type: str, pin: int):
        """Initialize the strip hardware.

        Arguments:
        strip_type -- SK6812_STRIP_TYPE or WS2812B_STRIP_TYPE; any other
                      value leaves the strip uninitialized.
        pin -- GPIO pin the strip's data line is connected to.
        """
        assert len(self.__led_positions) >= 1
        self.__type = strip_type

        if strip_type == SK6812_STRIP_TYPE:
            self.__setup_sk6812(pin)
        elif strip_type == WS2812B_STRIP_TYPE:
            self.__setup_ws2812b(pin)
        else:
            print("Unknown strip type", strip_type)

    def set_rgbw(self, led_index: int, r: int, g: int, b: int, w: int) -> None:
        """Set one LED's color; call ``show`` to display it.

        Arguments:
        led_index -- position of the LED on the strip, starting at 0.
        r, g, b, w -- red, green, blue and white levels (0-255).

        Does nothing if the strip type is unknown.
        """
        if self.__type == SK6812_STRIP_TYPE:
            self.__pixel_strip.setPixelColor(led_index, RGBW(g, r, b, w))
        elif self.__type == WS2812B_STRIP_TYPE:
            self.__pixel_strip.setPixelColor(led_index, Color(r, g, b, w))

    def fill(self, r: int, g: int, b: int, w: int=0) -> None:
        """Set every LED to the color (r, g, b, w); call ``show`` to display it."""
        for led_index in range(self.__pixel_strip.numPixels()):
            self.set_rgbw(led_index, r, g, b, w)

    def effect(self, color_at: Callable[[tuple[float, float, float]], tuple[int, int, int, int]]) -> None:
        """Color each LED by its position; call ``show`` to display it.

        Arguments:
        color_at -- function that takes an LED's (x, y, z) position and
                    returns its (r, g, b, w) color.
        """
        for led_index, position in enumerate(self.__led_positions):
            self.set_rgbw(led_index, *color_at(position))

    def off(self):
        """Set every LED to off; call ``show`` to display it."""
        self.fill(0, 0, 0, 0)

    def show(self):
        """Push the current LED colors to the strip."""
        self.__pixel_strip.show()
