from config import *
from sprites import Player


class game:
    def __init__(self):
        pygame.init()
        
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("RoadVenture")

        self.clock = pygame.time.Clock()

        self.pos_index = 0

        self.pos  =     [
            ( 30, 180 ),
            ( 30, 380 ),
            ( 30, 580 ) ]

        self.player = Player((WINDOW_WIDTH//2 - 500, WINDOW_HEIGHT//2 + 100), [])

        self.setup()

        self.running = True

    def setup(self):
        self.bg = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'skybg.png')).convert_alpha()
        self.bg = pygame.transform.scale( self.bg, ( WINDOW_WIDTH, WINDOW_HEIGHT))

        self.road = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'road.png')).convert_alpha()
        self.road = pygame.transform.scale( self.road, (WINDOW_WIDTH, WINDOW_HEIGHT - 100 ))

        self.midg = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Backgrounds', 'kapatagan1.png')).convert_alpha()
        self.midg = pygame.transform.scale( self.midg, (WINDOW_WIDTH, WINDOW_HEIGHT - 300))
    

    def run(self):

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d and not self.pos_index >= 2 :
                        self.pos_index += 1
                    elif event.key == pygame.K_a and not self.pos_index <= 0 :
                        self.pos_index -= 1

            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit(self.bg, (0,0))
            self.display_surface.blit(self.midg, (0,0))
            self.display_surface.blit(self.road, (0,100))

            self.display_surface.blit ( self.player.image , self.pos[self.pos_index])


            dt = self.clock.tick() / 1000

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            pygame.display.update()

gamee = game()
gamee.run()
pygame.quit()
