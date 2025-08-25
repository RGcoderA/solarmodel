import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np

# Constants for physics
G = 6.67430e-11  # Gravitational constant
TIMESTEP = 100000  # Scaled time step for simulation

# Planet class
class Planet:
    def __init__(self, name, mass, radius, position, velocity, color):
        self.name = name
        self.mass = mass
        self.radius = radius
        self.position = np.array(position, dtype=np.float64)
        self.velocity = np.array(velocity, dtype=np.float64)
        self.color = color

    def update_position(self, other_planets):
        """Updates velocity and position based on Newtonian physics."""
        force = np.zeros(3, dtype=np.float64)
        for planet in other_planets:
            if planet == self:
                continue
            r_vec = planet.position - self.position
            distance = np.linalg.norm(r_vec) + 1e-10  # Avoid division by zero
            force += (G * self.mass * planet.mass / distance**3) * r_vec

        acceleration = force / self.mass
        self.velocity += acceleration * TIMESTEP
        self.position += self.velocity * TIMESTEP

    def draw(self):
        """Render the planet as a sphere."""
        glColor3fv(self.color)
        glPushMatrix()
        glTranslatef(self.position[0] / 1e9, self.position[1] / 1e9, self.position[2] / 1e9)
        glutSolidSphere(self.radius / 1e7, 20, 20)  # Scale down the radius
        glPopMatrix()


# Initialize Pygame and OpenGL
def init():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    glEnable(GL_DEPTH_TEST)
    gluPerspective(45, display[0] / display[1], 0.1, 100)
    glTranslatef(0.0, 0.0, -20)


# Create solar system objects
sun = Planet("Sun", 1.989e30, 696340000, [0, 0, 0], [0, 0, 0], (1, 1, 0))
earth = Planet("Earth", 5.972e24, 6371000, [1.5e11, 0, 0], [0, 30000, 0], (0, 0, 1))
mars = Planet("Mars", 6.417e23, 3389500, [2.279e11, 0, 0], [0, 24000, 0], (1, 0, 0))
planets = [sun, earth, mars]

# Main Loop
def main():
    init()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        for planet in planets:
            planet.update_position(planets)  # Update physics
            planet.draw()  # Render planets
        pygame.display.flip()
        pygame.time.wait(10)

main()
