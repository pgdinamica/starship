from PIL import Image, ImageDraw
import numpy as np

def rotation_matrix(theta):
    """
    Calcula a matriz de rotação 2D para uma rotação no sentido anti-horário.

    Args:
        theta_graus (float): O ângulo de rotação em graus.

    Returns:
        numpy.ndarray: A matriz de rotação 2x2.
    """
    # Converte o ângulo de graus para radianos, pois as funções sin e cos do numpy
    # trabalham com radianos.
    theta_radianos = np.radians(theta)
    
    # Calcula o seno e o cosseno do ângulo
    c = np.cos(theta_radianos)
    s = np.sin(theta_radianos)
    
    # Monta a matriz de rotação
    # R(θ) = [[cos(θ), -sin(θ)],
    #         [sin(θ),  cos(θ)]]
    matriz = np.array([[c, -s], 
                       [s,  c]])
    
    return matriz

class Flame:
    def __init__(self, theta:int, colors:tuple):
        self._theta = theta
        self.out_color = colors[0]
        self.in_color = colors[1]

    @property
    def theta(self):
        return self._theta

    def draw(self, drawer: ImageDraw.ImageDraw):
        scale = 500
        cx, cy = 500, 500
        threshold1 = 0.6
        x1 = np.linspace(0, threshold1, 20)
        y1 = 1 - np.e ** (-5 * x1)

        threshold2 = 1 - np.e ** (-5 * threshold1)
        x2 = np.linspace(threshold2, 0, 20)
        y2 = -1/5 * np.log(1 - x2)

        # x3 = np.linspace(threshold2, threshold1, )
        x1 = x1 * scale
        y1 = y1 * scale
        x2 = x2 * scale
        y2 = y2 * scale
        points = list(zip(x1, y1)) + list(zip(x2, y2))
        rotated = np.array([rotation_matrix(self.theta) @ np.array(p) for p in points])
        # print(rotated)
        drawer.polygon(rotated.tolist(), 
                    self.out_color)
        small_scale = 0.7
        offset = 0.76 * (1 - small_scale) * scale
        x3 = x1 * small_scale + offset
        y3 = y1 * small_scale + offset
        x4 = x2 * small_scale + offset
        y4 = y2 * small_scale + offset
        points = np.array(list(zip(x3, y3)) + list(zip(x4, y4)))
        rotated = np.array([rotation_matrix(self.theta) @ np.array(p) for p in points])
        drawer.polygon(rotated.tolist(), 
                    self.in_color)

if __name__== '__main__':
    img = Image.new('RGB', (1000, 1000), (0, 0, 0))
    drawer = ImageDraw.Draw(img)
    colors = ((229, 87, 71), (248, 188, 82))
    flame = Flame(-135, colors)
    flame.draw(drawer)
    img.show()



