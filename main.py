from config import *


class game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("RoadVenture")

        self.clock = pygame.time.Clock()

        self.running = True

    def run(self):

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)

            self.display_surface.fill ((15, 25, 60))

            dt = self.clock.tick() / 1000

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            pygame.display.update()

gamee = game()
gamee.run()
pygame.quit()
