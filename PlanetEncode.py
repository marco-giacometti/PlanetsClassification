import numpy as np

def PlanetEnc(n):
    if n < 0 or n > 9:
        raise ValueError("Input must be an integer between 0 and 9")

    planets = [
        "Earth", "Jupiter", "Mars", "Mercury", "Moon",
        "Neptune", "Pluto", "Saturn", "Uranus", "Venus"
    ]

    return planets[n]
