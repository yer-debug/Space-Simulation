# simulation.py
import math

def update_planets(planets, sun):
    """
    Update the positions of all planets around the Sun.
    
    Parameters:
    - planets: list of planet dictionaries
    - sun: dictionary representing the Sun
    """
    sun_x = sun["x"]
    sun_y = sun["y"]

    for planet in planets:
        # Update orbit angle
        planet["angle"] += planet["orbit_speed"]

        # Update x, y position using circular orbit formula
        planet["x"] = sun_x + planet["orbit_radius"] * math.cos(planet["angle"])
        planet["y"] = sun_y + planet["orbit_radius"] * math.sin(planet["angle"])