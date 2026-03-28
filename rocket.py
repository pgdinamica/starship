from ship import Spaceship, PINK_COLOR
from PIL import ImageDraw
from shield import Shield

class Rocket(Spaceship):
    def __init__(self, name,
                 x, y, 
                 width, height, 
                 speed, color = PINK_COLOR,
                 acc=0.0,
                 shield: Shield = None):
        super().__init__(name, x, y, width, height, speed, color)
        self.acceleration = acc
        self.shield = shield

    def draw(self, drawer: ImageDraw.ImageDraw):
        # Body of the rocket (a vertical rectangle)
        body_tl_x = self.x - self.width // 3
        body_tl_y = self.y - self.height // 2
        body_br_x = self.x + self.width // 3
        body_br_y = self.y + self.height // 2
        
        # Nose cone (a triangle on top of the body)
        cone_p1 = (self.x, self.y - self.height * 0.7)
        cone_p2 = (body_tl_x, body_tl_y)
        cone_p3 = (body_br_x, body_tl_y)
        
        # Window (a small circle)
        win_radius = self.width / 4
        win_tl_x = self.x - win_radius
        win_tl_y = self.y - self.height * 0.2
        win_br_x = self.x + win_radius
        win_br_y = self.y 

        # --- Draw the components ---
        drawer.polygon([cone_p1, cone_p2, cone_p3], fill="red")
        drawer.rectangle([(body_tl_x, body_tl_y), (body_br_x, body_br_y)], fill=(200, 200, 200)) # Light gray
        drawer.ellipse([(win_tl_x, win_tl_y), (win_br_x, win_br_y)], fill=(100, 200, 255)) # Blueish window

        # GAMBIARRA
        self.shield._x = self.x
        self.shield._y = self.y
        self.shield.draw(drawer)
        
    def update_intro(self, bounds):
        super().update_intro(bounds)
        self.shield.theta += self.shield.speed

    def update_idle(self, bounds):
        super().update_idle(bounds)
        self.shield.theta += self.shield.speed

    def update_outro(self, bounds):
        super().update_outro(bounds)
        self.speed += self.acceleration
        self.shield.theta += self.shield.speed