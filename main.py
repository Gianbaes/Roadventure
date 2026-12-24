from config import *
from sprites import Player
from bgelem import bgelems
from obstacles import obstac


class game:
    def __init__(self):
        pygame.init()
        
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("RoadVenture")

        self.clock = pygame.time.Clock()

        self.pos_index = 0
        self.lose = False

        self.accelerated = False

        self.pos  =     [
            ( 30, 220 ),
            ( 30, 290 ),
            ( 30, 380 ),
            ( 30, 480 ),
            ( 30, 570 ),
            ( 30, 650 )
               ]

        self.bgelem_pos = (1200, 80)
        self.bgelem_ENDpos = ( -100, 80)

        self.bgelemspeed = 10

        self.player = Player((WINDOW_WIDTH//2 - 500, WINDOW_HEIGHT//2 + 100), [])

        self.setup()


        self.running = True

    def setup(self):
        self.bg = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'skybg.png')).convert_alpha()
        self.bg = pygame.transform.scale( self.bg, ( WINDOW_WIDTH, WINDOW_HEIGHT))

        self.road = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'road.png')).convert_alpha()
        self.road = pygame.transform.scale( self.road, (WINDOW_WIDTH, WINDOW_HEIGHT - 100 ))

        self.midg = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Backgrounds', 'kapatagan1.png')).convert_alpha()
        self.midg = pygame.transform.scale( self.midg, (WINDOW_WIDTH, WINDOW_HEIGHT - 400))

        self.ui = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'Ui.png')).convert_alpha()
        self.ui = pygame.transform.scale( self.ui, (WINDOW_WIDTH, WINDOW_HEIGHT  ))


    def run(self):
        
        bgelemss = bgelems(self.display_surface)
        obss = obstac(self.display_surface, self.player.rect)

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_d and not self.pos_index >= 5 :
                        self.pos_index += 1
                    elif event.key == pygame.K_a and not self.pos_index <= 0 :
                        self.pos_index -= 1

                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT :
                        self.accelerated = True

                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT :
                        self.accelerated = False

            

            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit(self.bg, (0,0))
            self.display_surface.blit(self.midg, (0,0))
            self.display_surface.blit(self.road, (0,100))

            
            
            bgelemss.run( self.accelerated)
            obss.run( self.accelerated)

            if obss.hit:
                self.lose = True
                print("hitt")
            else:
                print("nohit")

            self.player.rect.topleft = self.pos[self.pos_index]

            pygame.draw.rect(self.display_surface, (255,0,0), self.player.rect, 2) 

            self.display_surface.blit ( self.player.image , self.pos[self.pos_index])

            self.display_surface.blit(self.ui, (0,0))
            
            
        
            
            dt = self.clock.tick() / 1000

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            pygame.display.update()

gamee = game()
gamee.run()
pygame.quit()
