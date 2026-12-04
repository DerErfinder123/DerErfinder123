import arcade

BREITE = 1280
HÖHE = 720
SCHRITT = 10
MAX_GESCHWINDIGKEIT = 150

class Roboter:
    def __init__(self):
        self.x = BREITE / 2
        self.y = HÖHE / 2
        self.winkel = 0

        self.v_links = 0
        self.v_rechts = 0
        self.om = 0

    def update(self,delta_time):
        self.x += (self.v_links + self.v_rechts) / 2 * delta_time
        

    def draw(self):
        arcade.draw_circle_filled(self.x, self.y, 20, arcade.color.RED)
        arcade.draw_lbwh_rectangle_filled(self.x, self.y, 10, 5, arcade.color.GRAY)

class Simulation(arcade.Window):
    def __init__(self):
        super().__init__(BREITE, HÖHE,"Robotik -differentialantrieb")

        arcade.set_background_color((0, 18, 33))

        self.roboter = Roboter()
    def on_draw(self):
        self.clear()
        self.roboter.draw()

    def on_key_press(self, symbol, modifiers):
        ...
        if symbol == arcade.key.W:
            self.roboter.v_links += SCHRITT
        if symbol == arcade.key.S:
            self.roboter.v_links -= SCHRITT
        if symbol == arcade.key.UP:
            self.roboter.v_rechts += SCHRITT
        if symbol == arcade.key.DOWN:
            self.roboter.v_rechts -= SCHRITT

        self.roboter.v_links = max(-MAX_GESCHWINDIGKEIT, min(MAX_GESCHWINDIGKEIT, self.roboter.v_links))
        self.roboter.v_rechts = max(-MAX_GESCHWINDIGKEIT, min(MAX_GESCHWINDIGKEIT, self.roboter.v_rechts))
        print(self.roboter.v_links,self.roboter.v_rechts)
    def on_update(self, delta_time):
        self.roboter.update(delta_time)



Simulation()
arcade.run()
