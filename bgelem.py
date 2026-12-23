from config import *



class bgelems:
    def __init__(self, display_surface ):
        pygame.init()
        
        self.display_surface = display_surface
        

        self.clock = pygame.time.Clock()

        self.runningg = True

        self.bgelem_pos = (1200, 80)
        self.bgelem_pos2 = (1350, 80)
        self.bgelem_ENDpos = ( -100, 80)

        

        self.bgelemspeed = 5
        

        
        self.bg_elements_setup()
       

    def bg_elements_setup(self):
        
        self.bgelem = {
            "house_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_1.png')).convert_alpha(), (205, 175)),
            "house_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_2.png')).convert_alpha(), (205, 175)),
            "house_3"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_3.png')).convert_alpha(),  (205, 175))
        }

        self.bgelem2 = {
            "house_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_1.png')).convert_alpha(), (205, 175)),
            "house_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_2.png')).convert_alpha(), (205, 175)),
            "house_3"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_3.png')).convert_alpha(),  (205, 175))
        }
               
        
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [3,3,4]) [0]#random obsta
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [3,3,4]) [0]#random obsta
    

        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        self.bgelemrect.inflate_ip(-40, -50)

        self.bgelemrect2 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        self.bgelemrect2.inflate_ip(-40, -50)

    def loadingbgelem(self):
        
        image = self.bgelem[self.thebgelem]

        self.display_surface.blit(image, (self.bgelem_pos))     
       
    def bgelemmovement(self):
        target = pygame.math.Vector2(self.bgelem_ENDpos)
        bgelempos = pygame.math.Vector2(self.bgelem_pos)
        min_d = 5
        

        distance = bgelempos.distance_to(target)


        
        if distance > min_d :
                    direction = (target - bgelempos)/ distance 

                    newbgelempos = bgelempos + direction * self.bgelemspeed 

                    self.bgelem_pos = newbgelempos 

                    self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        if distance <= min_d  :              
            self.nextbgelem()           
 
    def nextbgelem(self):
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [3,3,4]) [0] #random obsta
    
        self.bgelem_pos = (1200, 80)
        self.bgelem_ENDpos = (-100, 80)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem()

        
        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        self.bgelemrect.inflate_ip(-40, -50)


    def loadingbgelem2(self):
        
        image = self.bgelem2[self.thebgelem2]

        self.display_surface.blit(image, (self.bgelem_pos2))     
       
    def bgelemmovement2(self):
        target2 = pygame.math.Vector2(self.bgelem_ENDpos)
        bgelempos2 = pygame.math.Vector2(self.bgelem_pos2)
        min_d = 5
        

        distance2 = bgelempos2.distance_to(target2)


        
        if distance2 > min_d :
                    direction = (target2 - bgelempos2)/ distance2 

                    newbgelempos2 = bgelempos2 + direction * self.bgelemspeed 

                    self.bgelem_pos2 = newbgelempos2 

                    self.bgelemrect2.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        if distance2 <= min_d  :              
            self.nextbgelem2()           
 
    def nextbgelem2(self):
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [3,3,4]) [0] #random obsta
    
        self.bgelem_pos2 = (1300, 80)
        self.bgelem_ENDpos = (-100, 80)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem2()

        
        self.bgelemrect2 = self.bgelem2[self.thebgelem2].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        self.bgelemrect2.inflate_ip(-40, -50)



    def run (self,  accelerating):
            print(accelerating)

            
            
        
            self.loadingbgelem()
            self.bgelemmovement()

            self.loadingbgelem2()
            self.bgelemmovement2()

            if accelerating:      
                self.bgelemspeed = 15
            elif not accelerating :
                self.bgelemspeed = 5


            