# main.py
import pygame
from celestial import sun, planets
import draw
import simulation

# --- Initialize Pygame ---
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation")

# --- Load images (optional) ---
# Images should be in assets folder
try:
    sun_img = pygame.image.load("assets/sun.jpg")
    sun_img = pygame.transform.scale(sun_img, (sun["radius"]*2, sun["radius"]*2))
    sun["img"] = sun_img
except:
    sun["img"] = None

planet_names = ["mercury", "venus", "earth", "mars"]
for i, planet in enumerate(planets):
    try:
        img = pygame.image.load(f"assets/{planet_names[i]}.jpg")
        img = pygame.transform.scale(img, (planet["radius"]*2, planet["radius"]*2))
        planet["img"] = img
    except:
        planet["img"] = None

# --- Set Sun at center ---
sun["x"] = WIDTH // 2
sun["y"] = HEIGHT // 2

# --- Main loop ---
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)  # Limit to 60 FPS

    # --- Event handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Update planet positions ---
    simulation.update_planets(planets, sun)

    # --- Draw everything ---
    draw.draw_all(screen, sun, planets)

# Quit Pygame
pygame.quit()