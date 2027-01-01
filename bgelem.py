from config import *



class bgelems:
    def __init__(self, display_surface, player_rect ):
        pygame.init()
        
        self.display_surface = display_surface
        self.player_rect = player_rect

        self.clock = pygame.time.Clock()

        self.runningg = True
        self.near_gasoline = False
        self.near_vulcanizing = False

        self.bgelem_pos = (1200,155)
        self.bgelem_pos2 = (1350,155)
        self.bgelem_pos3 = (2000, 105)
        self.bgelem_pos4 = (1250,175)
        self.bgelem_pos5 = (1400,145)

        self.bgelem_ENDpos = ( -300,155)
        self.bgelem_ENDpos3 = ( -300,105)
        self.bgelem_ENDpos4 = ( -300,175)
        self.bgelem_ENDpos5 = ( -300,145)
                

        

        self.bgelemspeed = 8
        

        
        self.bg_elements_setup()
       

    def bg_elements_setup(self):
        
        self.bgelem = {
            "house_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_1.png')).convert_alpha(), (125, 100)),
            "house_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_2.png')).convert_alpha(), (125, 100)),
            "house_3"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_3.png')).convert_alpha(),  (125, 100)),
            "gas_station"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'petrongas.png')).convert_alpha(),  (175, 100)),
            "vulcanizing"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'vulcanizing.png')).convert_alpha(),  (155, 100))
        }

        self.bgelem2 = {
            "house_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_1.png')).convert_alpha(), (125, 100)),
            "house_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_2.png')).convert_alpha(), (125, 100)),
            "house_3"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'house_3.png')).convert_alpha(),  (125, 100))
        }

        self.bgelem3 = {
            "mcdo" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'mcdo.png')).convert_alpha(), (195, 175)),
            "sevelev" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'seveneleven.png')).convert_alpha(), (195, 175)),
            "jollybee"  :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'jabee.png')).convert_alpha(),  (195, 175))
        }

        self.bgelem4 = {
            "sign1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'signs.png')).convert_alpha(), (100, 75)),
            "speed" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'speed.png')).convert_alpha(), (100, 75))
           }


        self.bgelem5 = {
            "tree1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'tree1.png')).convert_alpha(), (110, 115)),
            "tree2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Background_elements', 'tree2.png')).convert_alpha(), (110, 115))
            }

    
        
        #self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [3,3,3,0.5,0.5]) [0]#random obsta
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [0,0,0,5,5]) [0]
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [3,3,4]) [0]#random obsta
        self.thebgelem3 = random.choices(list(self.bgelem3.keys()), weights = [3,3,4]) [0]#random obsta
        self.thebgelem4 = random.choices(list(self.bgelem4.keys()), weights = [8, 2]) [0]#random obsta
        self.thebgelem5 = random.choices(list(self.bgelem5.keys()), weights = [5, 5]) [0]#random obsta
    

        self.bgelemrect = self.bgelem[self.thebgelem].get_rect()
        self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)
        self.bgelemrect.inflate_ip(-40, -50)

        self.bgelemrect2 = self.bgelem2[self.thebgelem2].get_rect()
        self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)
        self.bgelemrect2.inflate_ip(-40, -50)

        self.bgelemrect3 = self.bgelem3[self.thebgelem3].get_rect()
        self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)
        self.bgelemrect3.inflate_ip(-40, -50)

        self.bgelemrect4 = self.bgelem4[self.thebgelem4].get_rect()
        self.bgelemrect4.topleft = (self.bgelem_pos4[0] + 10, self.bgelem_pos4[1] + 30)
        self.bgelemrect4.inflate_ip(-40, -50)

        self.bgelemrect5 = self.bgelem5[self.thebgelem5].get_rect()
        self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)
        self.bgelemrect5.inflate_ip(-40, -50)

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

                    newbgelempos = bgelempos + direction * min(self.bgelemspeed, distance)

                    self.bgelem_pos = newbgelempos 

                    self.bgelemrect.topleft = (self.bgelem_pos[0] + 10, self.bgelem_pos[1] + 30)

        if distance <= min_d  :              
            self.nextbgelem()           
 
    def nextbgelem(self):
        self.thebgelem = random.choices(list(self.bgelem.keys()), weights = [3,3,3,0.5,0.5]) [0] #random obsta
    
        self.bgelem_pos = (1200,155)
        self.bgelem_ENDpos = (-300,155)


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

                    newbgelempos2 = bgelempos2 + direction * min(self.bgelemspeed, distance2) 

                    self.bgelem_pos2 = newbgelempos2 

                    self.bgelemrect2.topleft = (self.bgelem_pos2[0] + 10, self.bgelem_pos2[1] + 30)

        if distance2 <= min_d  :              
            self.nextbgelem2()           
 
    def nextbgelem2(self):
        self.thebgelem2 = random.choices(list(self.bgelem2.keys()), weights = [3,3,4]) [0] #random obsta
    
        self.bgelem_pos2 = (1300,155)
        self.bgelem_ENDpos = (-100,155)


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

                    newbgelempos3 = bgelempos3 + direction * min(self.bgelemspeed, distance3) 

                    self.bgelem_pos3 = newbgelempos3 

                    self.bgelemrect3.topleft = (self.bgelem_pos3[0] + 10, self.bgelem_pos3[1] + 30)

        if distance3 <= min_d  :              
            self.nextbgelem3()           
 
    def nextbgelem3(self):
        self.thebgelem3 = random.choices(list(self.bgelem3.keys()), weights = [3,3,4]) [0] #random obsta
    
        self.bgelem_pos3 = (2000,105)
        self.bgelem_ENDpos3 = ( -300,105)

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

                    newbgelempos4 = bgelempos4 + direction * min(self.bgelemspeed, distance4) 

                    self.bgelem_pos4 = newbgelempos4 

                    self.bgelemrect4.topleft = (self.bgelem_pos4[0] + 10, self.bgelem_pos4[1] + 30)

        if distance4 <= min_d  :              
            self.nextbgelem4()           
    
    def nextbgelem4(self):
        self.thebgelem4 = random.choices(list(self.bgelem4.keys()), weights = [8,2]) [0] #random obsta
    
        self.bgelem_pos4 = (1250,175)
        self.bgelem_ENDpos4 = ( -300,175)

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

                    newbgelempos5 = bgelempos5 + direction * min(self.bgelemspeed, distance5) 

                    self.bgelem_pos5 = newbgelempos5 

                    self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)

        if distance5 <= min_d  :              
            self.nextbgelem5()           
    
    def nextbgelem5(self):
        self.thebgelem5 = random.choices(list(self.bgelem5.keys()), weights = [5, 5]) [0] #random obsta
    
        self.bgelem_pos5 = (1400,145)
        self.bgelem_ENDpos5 = ( -300,145)

        image = self.bgelem[self.thebgelem]
    
        self.loadingbgelem5()

        
        self.bgelemrect5 = self.bgelem5[self.thebgelem5].get_rect()
        self.bgelemrect5.topleft = (self.bgelem_pos5[0] + 10, self.bgelem_pos5[1] + 30)

        self.bgelemrect5.inflate_ip(-40, -50)




    def run (self,  accelerating, speed):
            
        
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

            if self.bgelemrect.colliderect(self.player_rect):
                if self.thebgelem == "gas_station" :
                    self.near_gasoline = True
                if self.thebgelem == "vulcanizing":
                    self.near_vulcanizing = True
            else:
                self.near_gasoline = False
                self.near_vulcanizing = False
                 

           
            self.bgelemspeed =  self.roadelemspeed = 5 + (speed - 2) * (20/63)


            