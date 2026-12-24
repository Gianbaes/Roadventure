from config import *



class obstac:
    def __init__(self, display_surface ):
        pygame.init()
        
        self.display_surface = display_surface
        

        self.clock = pygame.time.Clock()

        self.runningg = True

        self.bgelem_pos = (1200, 180)
        self.bgelem_ENDpos = ( -300, 180)
        self.bgelem_pos2 = (2000, 380)
        self.bgelem_ENDpos2 = ( -400, 380)
        self.bgelem_pos3 = (1500, 580)
        self.bgelem_ENDpos3 = ( -480, 580)

        

        self.bgelemspeed = 5
        self.bgelemspeed2 = 5
        self.bgelemspeed3 = 5
        

        
        self.bg_elements_setup()
       

    def bg_elements_setup(self):
        
        self.bgelem = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (205, 175)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (205, 175))
            
        }

        self.bgelem2 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (205, 175)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (205, 175))
            
        }

        self.bgelem3 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (205, 175)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (205, 175))
            
        }
               
        
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem3 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
    

        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        self.bgelemrect.inflate_ip(-40, -50)

        self.bgelemrect2 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        self.bgelemrect2.inflate_ip(-40, -50)

        self.bgelemrect3 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)

        self.bgelemrect3.inflate_ip(-40, -50)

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
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos = (1200, 180)
        self.bgelem_ENDpos = ( -400, 180)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem()

        
        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        self.bgelemrect.inflate_ip(-40, -50)


    def loadingbgelem2(self):
        
        image = self.bgelem2[self.thebgelem2]

        self.display_surface.blit(image, (self.bgelem_pos2))     
       
    def bgelemmovement2(self):
        target2 = pygame.math.Vector2(self.bgelem_ENDpos2)
        bgelempos2 = pygame.math.Vector2(self.bgelem_pos2)
        min_d = 5
        

        distance2 = bgelempos2.distance_to(target2)


        
        if distance2 > min_d :
                    direction = (target2 - bgelempos2)/ distance2 

                    newbgelempos2 = bgelempos2 + direction * self.bgelemspeed 

                    self.bgelem_pos2 = newbgelempos2 

                    self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        if distance2 <= min_d  :              
            self.nextbgelem2()           
 
    def nextbgelem2(self):
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos2 = (1450, 380)
        self.bgelem_ENDpos2 = ( -400, 380)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem2()

        
        self.bgelemrect2 = self.bgelem2[self.thebgelem2].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        self.bgelemrect2.inflate_ip(-40, -50)


    def loadingbgelem3(self):
        
        image = self.bgelem3[self.thebgelem3]

        self.display_surface.blit(image, (self.bgelem_pos3))     
       
    def bgelemmovement3(self):
        target3 = pygame.math.Vector2(self.bgelem_ENDpos3)
        bgelempos3 = pygame.math.Vector2(self.bgelem_pos3)
        min_d = 5
        

        distance3 = bgelempos3.distance_to(target3)


        
        if distance3 > min_d :
                    direction = (target3 - bgelempos3)/ distance3 

                    newbgelempos3 = bgelempos3 + direction * self.bgelemspeed 

                    self.bgelem_pos3 = newbgelempos3 

                    self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)

        if distance3 <= min_d  :              
            self.nextbgelem3()           
 
    def nextbgelem3(self):
        self.thebgelem3 = random.choices(list(self.bgelem3.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos3 = (1550, 580)
        self.bgelem_ENDpos3 = ( -480, 580)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem3()

        
        self.bgelemrect3 = self.bgelem3[self.thebgelem3].get_rect()
        self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)

        self.bgelemrect3.inflate_ip(-40, -50)



    def run (self,  accelerating):
            print(accelerating)

            
            
        
            self.loadingbgelem()
            self.bgelemmovement()

            self.loadingbgelem2()
            self.bgelemmovement2()

            self.loadingbgelem3()
            self.bgelemmovement3()

            if accelerating:      
                self.bgelemspeed = 15
            elif not accelerating :
                self.bgelemspeed = 5


            