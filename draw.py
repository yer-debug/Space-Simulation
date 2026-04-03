# draw.py
import pygame

def draw_all(screen, sun, planets):
    """
    Draw the Sun, planets, and their orbits on the screen.
    
    Parameters:
    - screen: pygame display surface
    - sun: dictionary representing the Sun
    - planets: list of dictionaries for each planet
    """
    # Clear the screen with dark space color
    screen.fill((0, 0, 20))  # dark blue background

    # --- Draw Sun ---
    if sun.get("img"):
        rect = sun["img"].get_rect(center=(int(sun["x"]), int(sun["y"])))
        screen.blit(sun["img"], rect)
    else:
        pygame.draw.circle(screen, sun["color"], (int(sun["x"]), int(sun["y"])), sun["radius"])

    # --- Draw planets and orbits ---
    for planet in planets:
        # Draw orbit as faint circle
        pygame.draw.circle(screen, (100, 100, 100), (int(sun["x"]), int(sun["y"])), planet["orbit_radius"], 1)

        # Draw planet image if exists
        if planet.get("img"):
            rect = planet["img"].get_rect(center=(int(planet["x"]), int(planet["y"])))
            screen.blit(planet["img"], rect)
        else:
            pygame.draw.circle(screen, planet.get("color", (200, 200, 200)),
                               (int(planet["x"]), int(planet["y"])), planet["radius"])

    # Update the display
    pygame.display.update()