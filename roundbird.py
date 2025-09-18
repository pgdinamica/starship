from ship import Spaceship
from PIL import ImageDraw

class RoundBird(Spaceship):
    def __init__(self, name, 
                 x, y, 
                 width, height, 
                 speed, color = ...):
        super().__init__(name, x, y, width, height, speed, color)

    def draw(self, drawer: ImageDraw.ImageDraw):
        blue = (83, 144, 167)
        green = (75, 99, 108)
        yellow = (248, 188, 82)
        red = (229, 87, 71)

        # desenha o retângulo que lembra uma asa aberta
        top_left = (self.x - self.width //2, 
                    self.y - self.height // 10)
        bottom_right = (self.x + self.width // 2,
                        self.y + self.height // 10)
        # drawer.rectangle((top_left, bottom_right), green)
        drawer.rounded_rectangle((top_left, bottom_right), 4, green)

        c_center = (self.x, self.y)
        outer_r = self.width // 4
        inner_r = outer_r // 2

        # desenha região trapezoidal, usando um triângulo como truque (ideia de @GuedesInDev)
        w1 = 1.1
        w2 = 2.8
        p1 = (self.x, self.y)
        p2 = (self.x - w1 * inner_r, self.y + w2 * inner_r)
        p3 = (self.x + w1 * inner_r, self.y + w2 * inner_r)
        drawer.polygon((p1, p2, p3), green)

        # desenha o círculo maior
        drawer.circle(c_center, outer_r, blue)
        # desenha o círculo menor
        drawer.circle(c_center, inner_r, yellow)




        