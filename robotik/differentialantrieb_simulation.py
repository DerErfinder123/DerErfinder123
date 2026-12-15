import arcade
from math import sin, cos
RADABSTAND = 20

BREITE = 1280
HÖHE = 720
SCHRITT = 10
MAX_GESCHWINDIGKEIT = 150

class Roboter:
    def __init__(self):
        self.x = BREITE / 2
        self.y = HÖHE / 2
        self.winkel = 0 # TODO!

        self.v_links = 0
        self.v_rechts = 0

    def update(self, delta_time):
        self.winkel = delta_time * (self.v_rechts - self.v_links) / RADABSTAND
        self.x += (self.v_links + self.v_rechts) / 2 * delta_time * cos(self.winkel)
        self.y += (self.v_links + self.v_rechts) / 2 * delta_time * sin(self.winkel)


    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, 20, arcade.color.RED)
        arcade.draw_line(self.x, self.y, self.x + 40 * cos(self.winkel), self.y + 40 * sin(self.winkel), arcade.color.WHITE, 4)

class Simulation(arcade.Window):
    def __init__(self):
        super().__init__(BREITE, HÖHE, "Robotik - Differentialantrieb")

        arcade.set_background_color((0, 18, 33))

        self.roboter = Roboter()

    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.W:
            self.roboter.v_links += SCHRITT
        if symbol == arcade.key.S:
            self.roboter.v_links -= SCHRITT
        if symbol == arcade.key.UP:
            self.roboter.v_rechts += SCHRITT
        if symbol == arcade.key.DOWN:
            self.roboter.v_rechts -= SCHRITT
            
        self.roboter.v_links = max(-MAX_GESCHWINDIGKEIT, min(MAX_GESCHWINDIGKEIT, self.roboter.v_links))

    def on_update(self, delta_time):
        self.roboter.update(delta_time)

    def on_draw(self):
        self.clear()

        self.roboter.draw()

Simulation()
arcade.run()
