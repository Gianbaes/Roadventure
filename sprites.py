from config import * 
import json


class Player(pygame.sprite.Sprite):
    def __init__ (self, pos, groups):


        self.player_frames = [
                                 pygame.image.load(os.path.join (BASE_DIR, 'data', 'Skins', 'skin1_0.png')).convert_alpha()
                              ]
        
       
        self.image_index =  0

        self.moving = True

        self.clock = pygame.time.Clock
        self.image = self.player_frames[0]
        #self.image = pygame.transform.scale(self.image, (100,80))
        self.image = pygame.transform.scale(self.image, (200,180))


        self.rect = self.image.get_frect(center = pos)

   