from PIL import ImageDraw

PINK_COLOR = (246, 71, 255)

SPEED_THRESHOLD = 100

class Spaceship:
    def __init__(self, name, 
                 x:int, y:int, 
                 width:int, height:int, 
                 speed:int,
                 color:tuple=PINK_COLOR):
        self.name = name
        self._x = x
        self._y = y
        self.width = width
        self.height = height
        self.speed = speed
        self.color = color

        # para animação estacionária
        self._idle_direction = 1
        self._idle_factor = 0.25
        self._idle_range = 7

    @property
    def x(self):
        return self._x
    
    @property
    def y(self):
        return self._y
    
    @property
    def speed(self):
        return self._speed
    
    @speed.setter
    def speed(self, value):
        if abs(value) < SPEED_THRESHOLD:
            self._speed = value
        else:
            self._speed = (SPEED_THRESHOLD if value > 0 
                           else - SPEED_THRESHOLD)

    def draw(self, drawer:ImageDraw.ImageDraw):
        top_left_x = self.x - self.width // 2
        top_left_y = self.y - self.height // 2
        bottom_right_x = self.x + self.width // 2
        bottom_right_y = self.y + self.height // 2

        drawer.rectangle((top_left_x, top_left_y, bottom_right_x, bottom_right_y), self.color)

    def _idle_target(self, bounds):
        return (bounds[0]//2, bounds[1]//2)

    def update_idle(self, bounds:tuple):
        self._y += (self.speed * self._idle_factor) * self._idle_direction

        target = self._idle_target(bounds)
        if abs(self._y - target[1]) > self._idle_range:
            self._idle_direction = - self._idle_direction

    def update_intro(self, bounds:tuple):
        target_y = bounds[1]//2

        if self._y > target_y:
            self._y -= self.speed

    def update_outro(self, bounds:tuple):
        if self._y + self.height//2 > 0:
            self._y -= self.speed


if __name__ == '__main__':
    ship = Spaceship("Nave Mãe", 100, 200, 50, 100, 5)
    # # Não é desejável que uma linha como essa exista
    # print(ship._x)
    # # Ok, mas não ideal
    # # print(ship.x())
    # # o ideal seria algo assim:
    # print(ship.x)
    # print("Leu e foi SHOW")
    # # mas sem a possibilidade de
    # print("Agora vai dar ruim")
    # ship.x = 8
    print("V0", ship.speed)
    ship.speed = 80
    print("V1 ", ship.speed)
    ship.speed = 110
    print("V2", ship.speed)
    ship.speed = -77
    print("V3", ship.speed)
    ship.speed = -200
    print("V4", ship.speed)
