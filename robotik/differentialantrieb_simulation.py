import arcade

BREITE = 1280
HÖHE = 720

class Roboter:
    def __init__(self):
        self.x = BREITE / 2
        self.y = HÖHE / 2
        self.winkel = 0

        self.v_links = 0
        self.v_rechts = 0
        ...

    def update(self,delta_time):
        ...

    def draw(self):
        ...

class Simulation(arcade.Window):
    def __init__(self):
        super().__init__(BREITE, HÖHE,"Robotik -differentialantrieb")

        arcade.set_background_color((0, 18, 33))

        self.roboter = Roboter()
    def on_draw(self):
        self.clear()
        self.roboter.draw()



Simulation()
arcade.run()
