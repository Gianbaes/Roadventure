from config import *



class obstac:
    def __init__(self, display_surface ):
        pygame.init()
        
        self.display_surface = display_surface
        

        self.clock = pygame.time.Clock()

        self.runningg = True

        self.bgelem_pos = (1470, 220)
        self.bgelem_ENDpos = ( -300, 220)

        self.bgelem_pos2 = (1650, 290)
        self.bgelem_ENDpos2 = ( -400, 290)

        self.bgelem_pos3 = (1300, 380)
        self.bgelem_ENDpos3 = ( -450, 380)

        self.bgelem_pos4 = (1900, 480)
        self.bgelem_ENDpos4 = ( -480, 480)

        self.bgelem_pos5 = (1400, 580)
        self.bgelem_ENDpos5 = ( -380, 580)

        self.bgelem_pos6 = (2100, 650)
        self.bgelem_ENDpos6 = ( -420, 650)

        

        self.bgelemspeed = 8

        

        
        self.bg_elements_setup()
       

    def bg_elements_setup(self):
        
        self.bgelem = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
            
        }

        self.bgelem2 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
            
        }

        self.bgelem3 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
            
        }

        self.bgelem4 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
                    
                }

        self.bgelem5 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
                    
                }

        self.bgelem6 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75))
                    
                }
               
        
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem3 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem4 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem5 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
        self.thebgelem6 = random.choices(list(self.bgelem2.keys()), weights = [5,5]) [0]#random obsta
    

        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)
        self.bgelemrect.inflate_ip(-40, -50)


        self.bgelemrect2 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)
        self.bgelemrect2.inflate_ip(-40, -50)


        self.bgelemrect3 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)
        self.bgelemrect3.inflate_ip(-40, -50)


        self.bgelemrect4 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect4.topleft = (self.bgelem_pos4[0] + 10, self.bgelem_pos4[1] + 30)
        self.bgelemrect4.inflate_ip(-40, -50)


        self.bgelemrect5 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)
        self.bgelemrect5.inflate_ip(-40, -50)


        self.bgelemrect6 = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect6.topleft = (self.bgelem_pos6[0] + 10, self.bgelem_pos6[1] + 30)
        self.bgelemrect6.inflate_ip(-40, -50)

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
    
        self.bgelem_pos = (1200, 220)
        self.bgelem_ENDpos = ( -400, 220)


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
    
        self.bgelem_pos2 = (1450, 290)
        self.bgelem_ENDpos2 = ( -400, 290)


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
    
        self.bgelem_pos3 = (1750, 380)
        self.bgelem_ENDpos3 = ( -450, 380)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem3()

        
        self.bgelemrect3 = self.bgelem3[self.thebgelem3].get_rect()
        self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)

        self.bgelemrect3.inflate_ip(-40, -50)



    def loadingbgelem4(self):
        
        image = self.bgelem4[self.thebgelem4]

        self.display_surface.blit(image, (self.bgelem_pos4))     
       
    def bgelemmovement4(self):
        target4 = pygame.math.Vector2(self.bgelem_ENDpos4)
        bgelempos4 = pygame.math.Vector2(self.bgelem_pos4)
        min_d = 5
        

        distance4 = bgelempos4.distance_to(target4)


        
        if distance4 > min_d :
                    direction = (target4 - bgelempos4)/ distance4 

                    newbgelempos4 = bgelempos4 + direction * self.bgelemspeed 

                    self.bgelem_pos4 = newbgelempos4 

                    self.bgelemrect4.topleft = (self.bgelem_pos4[0] + 10, self.bgelem_pos4[1] + 30)

        if distance4 <= min_d  :              
            self.nextbgelem4()           
 
    def nextbgelem4(self):
        self.thebgelem4 = random.choices(list(self.bgelem4.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos4 = (1300, 480)
        self.bgelem_ENDpos4 = ( -480, 480)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem4()

        
        self.bgelemrect4 = self.bgelem4[self.thebgelem4].get_rect()
        self.bgelemrect4.topleft = (self.bgelem_pos4[0] + 10, self.bgelem_pos4[1] + 30)

        self.bgelemrect4.inflate_ip(-40, -50)



    def loadingbgelem5(self):
        
        image = self.bgelem5[self.thebgelem5]

        self.display_surface.blit(image, (self.bgelem_pos5))     
       
    def bgelemmovement5(self):
        target5 = pygame.math.Vector2(self.bgelem_ENDpos5)
        bgelempos5 = pygame.math.Vector2(self.bgelem_pos5)
        min_d = 5
        

        distance5 = bgelempos5.distance_to(target5)


        
        if distance5 > min_d :
                    direction = (target5 - bgelempos5)/ distance5 

                    newbgelempos5 = bgelempos5 + direction * self.bgelemspeed 

                    self.bgelem_pos5 = newbgelempos5 

                    self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)

        if distance5 <= min_d  :              
            self.nextbgelem5()           
 
    def nextbgelem5(self):
        self.thebgelem5 = random.choices(list(self.bgelem5.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos5 = (1600, 580)
        self.bgelem_ENDpos5 = ( -380, 580)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem5()

        
        self.bgelemrect5 = self.bgelem5[self.thebgelem5].get_rect()
        self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)

        self.bgelemrect5.inflate_ip(-40, -50)



    def loadingbgelem6(self):
        
        image = self.bgelem6[self.thebgelem6]

        self.display_surface.blit(image, (self.bgelem_pos6))     
       
    def bgelemmovement6(self):
        target6 = pygame.math.Vector2(self.bgelem_ENDpos6)
        bgelempos6 = pygame.math.Vector2(self.bgelem_pos6)
        min_d = 5
        

        distance6 = bgelempos6.distance_to(target6)


        
        if distance6 > min_d :
                    direction = (target6 - bgelempos6)/ distance6 

                    newbgelempos6 = bgelempos6 + direction * self.bgelemspeed 

                    self.bgelem_pos6 = newbgelempos6 

                    self.bgelemrect6.topleft = (self.bgelem_pos6[0] + 10, self.bgelem_pos6[1] + 30)

        if distance6 <= min_d  :              
            self.nextbgelem6()           
 
    def nextbgelem6(self):
        self.thebgelem6 = random.choices(list(self.bgelem6.keys()), weights = [5,5]) [0] #random obsta
    
        self.bgelem_pos6 = (1900, 650)
        self.bgelem_ENDpos6 = ( -420, 650)


        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem6()

        
        self.bgelemrect6 = self.bgelem6[self.thebgelem6].get_rect()
        self.bgelemrect6.topleft = (self.bgelem_pos6[0] + 10, self.bgelem_pos6[1] + 30)

        self.bgelemrect6.inflate_ip(-40, -50)







    def run (self,  accelerating):
            print(accelerating)

            
            
        
            self.loadingbgelem()
            self.bgelemmovement()

            self.loadingbgelem2()
            self.bgelemmovement2()

            self.loadingbgelem3()
            self.bgelemmovement3()

            self.loadingbgelem4()
            self.bgelemmovement4()

            self.loadingbgelem5()
            self.bgelemmovement5()

            self.loadingbgelem6()
            self.bgelemmovement6()

            if accelerating:      
                self.bgelemspeed = 15
            elif not accelerating :
                self.bgelemspeed = 5


            