from config import *



class obstac:
    def __init__(self, display_surface, player_rect ):
        pygame.init()
        
        self.display_surface = display_surface
        self.player_rect = player_rect
        self.hit_truck = False
        self.hit_car = False
        self.hit_van = False
        self.hit_coin = False

        self.clock = pygame.time.Clock()

        self.runningg = True 

        self.roadelem_pos = (1470, 220)
        self.roadelem_ENDpos = ( -300, 220)

        self.roadelem_pos2 = (1650, 290)
        self.roadelem_ENDpos2 = ( -400, 290)

        self.roadelem_pos3 = (1300, 380)
        self.roadelem_ENDpos3 = ( -450, 380)

        self.roadelem_pos4 = (1900, 480)
        self.roadelem_ENDpos4 = ( -480, 480)

        self.roadelem_pos5 = (1400, 580)
        self.roadelem_ENDpos5 = ( -380, 580)

        self.roadelem_pos6 = (2100, 650)
        self.roadelem_ENDpos6 = ( -420, 650)

        self.roadelemspeeds = [8,10,12,14,16,20,30
                                ]        

        self.roadelemspeed = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
        self.roadelemspeed2 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
        self.roadelemspeed3 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
        self.roadelemspeed4 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
        self.roadelemspeed5 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
        self.roadelemspeed6 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]

        

        
        self.road_elements_setup()
       

    def road_elements_setup(self):
        
        self.roadelem = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))
        }

        self.roadelem2 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))
        }

        self.roadelem3 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))
        }

        self.roadelem4 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))     
                }

        self.roadelem5 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))      
                }

        self.roadelem6 = {
            "car_1" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'blue_car.png')).convert_alpha(), (100, 75)),
            "car_2" :  pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'green_car.png')).convert_alpha(), (100, 75)),
            "white_van" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'L3900.png')).convert_alpha(), (130, 75)),
            "Blue_truck" : pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'truck1.png')).convert_alpha(), (180, 75)),
            "coins": pygame.transform.scale(pygame.image.load(os.path.join(BASE_DIR, 'data', 'Obstacles', 'coin.png')).convert_alpha(), (70, 70))        
                }
               
        
        self.theroadelem = random.choices(list(self.roadelem.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
        self.theroadelem2 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
        self.theroadelem3 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
        self.theroadelem4 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
        self.theroadelem5 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
        self.theroadelem6 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0]#random obsta
    

        self.roadelemrect = self.roadelem[self.theroadelem].get_rect()
        self.roadelemrect.topleft = (self.roadelem_pos[0] + 10, self.roadelem_pos[1] + 30)
        self.roadelemrect.inflate_ip(-40, -50)


        self.roadelemrect2 = self.roadelem[self.theroadelem2].get_rect()
        self.roadelemrect2.topleft = (self.roadelem_pos2[0] + 10, self.roadelem_pos2[1] + 30)
        self.roadelemrect2.inflate_ip(-40, -50)


        self.roadelemrect3 = self.roadelem[self.theroadelem3].get_rect()
        self.roadelemrect3.topleft = (self.roadelem_pos3[0] + 10, self.roadelem_pos3[1] + 30)
        self.roadelemrect3.inflate_ip(-40, -50)


        self.roadelemrect4 = self.roadelem[self.theroadelem4].get_rect()
        self.roadelemrect4.topleft = (self.roadelem_pos4[0] + 10, self.roadelem_pos4[1] + 30)
        self.roadelemrect4.inflate_ip(-40, -50)


        self.roadelemrect5 = self.roadelem[self.theroadelem5].get_rect()
        self.roadelemrect5.topleft = (self.roadelem_pos5[0] + 10, self.roadelem_pos5[1] + 30)
        self.roadelemrect5.inflate_ip(-40, -50)


        self.roadelemrect6 = self.roadelem[self.theroadelem6].get_rect()
        self.roadelemrect6.topleft = (self.roadelem_pos6[0] + 10, self.roadelem_pos6[1] + 30)
        self.roadelemrect6.inflate_ip(-40, -50)



    def loadingroadelem(self):
        
        image = self.roadelem[self.theroadelem]

        self.display_surface.blit(image, (self.roadelem_pos))     
       
    def roadelemmovement(self):
        target = pygame.math.Vector2(self.roadelem_ENDpos)
        roadelempos = pygame.math.Vector2(self.roadelem_pos)
        min_d = 5
        

        distance = roadelempos.distance_to(target)


        
        if distance > min_d :
                    direction = (target - roadelempos)/ distance 

                    newroadelempos = roadelempos + direction * min(self.roadelemspeed, distance)

                    self.roadelem_pos = newroadelempos 

                    self.roadelemrect.topleft = (self.roadelem_pos[0] + 10, self.roadelem_pos[1] + 30)

        if distance <= min_d  :              
            self.nextroadelem() 
    
    def nextroadelem(self):
        self.theroadelem = random.choices(list(self.roadelem.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos = (1200, 220)
        self.roadelem_ENDpos = ( -400, 220)


        image = self.roadelem[self.theroadelem]
    
        self.loadingroadelem()

        
        self.roadelemrect = self.roadelem[self.theroadelem].get_rect()
        self.roadelemrect.topleft = (self.roadelem_pos[0] + 10, self.roadelem_pos[1] + 30)

        self.roadelemrect.inflate_ip(-40, -50)


    def loadingroadelem2(self):
        
        image = self.roadelem2[self.theroadelem2]

        self.display_surface.blit(image, (self.roadelem_pos2))     
       
    def roadelemmovement2(self):
        target2 = pygame.math.Vector2(self.roadelem_ENDpos2)
        roadelempos2 = pygame.math.Vector2(self.roadelem_pos2)
        min_d = 5
        

        distance2 = roadelempos2.distance_to(target2)


        
        if distance2 > min_d :
                    direction = (target2 - roadelempos2)/ distance2 

                    newroadelempos2 = roadelempos2 + direction *  min(self.roadelemspeed2, distance2)

                    self.roadelem_pos2 = newroadelempos2 

                    self.roadelemrect2.topleft = (self.roadelem_pos2[0] + 10, self.roadelem_pos2[1] + 30)

        if distance2 <= min_d  :              
            self.nextroadelem2()       
 
    def nextroadelem2(self):
        self.theroadelem2 = random.choices(list(self.roadelem2.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos2 = (1450, 290)
        self.roadelem_ENDpos2 = ( -400, 290)


        image = self.roadelem[self.theroadelem]

        self.loadingroadelem2()

        
        self.roadelemrect2 = self.roadelem2[self.theroadelem2].get_rect()
        self.roadelemrect2.topleft = (self.roadelem_pos2[0] + 10, self.roadelem_pos2[1] + 30)

        self.roadelemrect2.inflate_ip(-40, -50)


    def loadingroadelem3(self):
        
        image = self.roadelem3[self.theroadelem3]

        self.display_surface.blit(image, (self.roadelem_pos3))     
       
    def roadelemmovement3(self):
        target3 = pygame.math.Vector2(self.roadelem_ENDpos3)
        roadelempos3 = pygame.math.Vector2(self.roadelem_pos3)
        min_d = 5
        

        distance3 = roadelempos3.distance_to(target3)


        
        if distance3 > min_d :
                    direction = (target3 - roadelempos3)/ distance3 

                    newroadelempos3 = roadelempos3 + direction *  min(self.roadelemspeed3, distance3)

                    self.roadelem_pos3 = newroadelempos3 

                    self.roadelemrect3.topleft = (self.roadelem_pos3[0] + 10, self.roadelem_pos3[1] + 30)

        if distance3 <= min_d  :              
            self.nextroadelem3()         
 
    def nextroadelem3(self):
        self.theroadelem3 = random.choices(list(self.roadelem3.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos3 = (1750, 380)
        self.roadelem_ENDpos3 = ( -450, 380)


        image = self.roadelem[self.theroadelem]
    
        self.loadingroadelem3()

        
        self.roadelemrect3 = self.roadelem3[self.theroadelem3].get_rect()
        self.roadelemrect3.topleft = (self.roadelem_pos3[0] + 10, self.roadelem_pos3[1] + 30)

        self.roadelemrect3.inflate_ip(-40, -50)



    def loadingroadelem4(self):
        
        image = self.roadelem4[self.theroadelem4]

        self.display_surface.blit(image, (self.roadelem_pos4))     
       
    def roadelemmovement4(self):
        target4 = pygame.math.Vector2(self.roadelem_ENDpos4)
        roadelempos4 = pygame.math.Vector2(self.roadelem_pos4)
        min_d = 5
        

        distance4 = roadelempos4.distance_to(target4)


        
        if distance4 > min_d :
                    direction = (target4 - roadelempos4)/ distance4 

                    newroadelempos4 = roadelempos4 + direction *  min(self.roadelemspeed4, distance4) 

                    self.roadelem_pos4 = newroadelempos4 

                    self.roadelemrect4.topleft = (self.roadelem_pos4[0] + 10, self.roadelem_pos4[1] + 30)

        if distance4 <= min_d  :              
            self.nextroadelem4()    

    def nextroadelem4(self):
        self.theroadelem4 = random.choices(list(self.roadelem4.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos4 = (1300, 480)
        self.roadelem_ENDpos4 = ( -480, 480)


        image = self.roadelem[self.theroadelem]
    
        self.loadingroadelem4()

        
        self.roadelemrect4 = self.roadelem4[self.theroadelem4].get_rect()
        self.roadelemrect4.topleft = (self.roadelem_pos4[0] + 10, self.roadelem_pos4[1] + 30)

        self.roadelemrect4.inflate_ip(-40, -50)



    def loadingroadelem5(self):
        
        image = self.roadelem5[self.theroadelem5]

        self.display_surface.blit(image, (self.roadelem_pos5))     
       
    def roadelemmovement5(self):
        target5 = pygame.math.Vector2(self.roadelem_ENDpos5)
        roadelempos5 = pygame.math.Vector2(self.roadelem_pos5)
        min_d = 5
        

        distance5 = roadelempos5.distance_to(target5)


        
        if distance5 > min_d :
                    direction = (target5 - roadelempos5)/ distance5 

                    newroadelempos5 = roadelempos5 + direction *  min(self.roadelemspeed5, distance5) 

                    self.roadelem_pos5 = newroadelempos5 

                    self.roadelemrect5.topleft = (self.roadelem_pos5[0] + 10, self.roadelem_pos5[1] + 30)

        if distance5 <= min_d  :              
            self.nextroadelem5()   
      
    def nextroadelem5(self):
        self.theroadelem5 = random.choices(list(self.roadelem5.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos5 = (1600, 580)
        self.roadelem_ENDpos5 = ( -380, 580)


        image = self.roadelem[self.theroadelem]
        
        self.loadingroadelem5()

        
        self.roadelemrect5 = self.roadelem5[self.theroadelem5].get_rect()
        self.roadelemrect5.topleft = (self.roadelem_pos5[0] + 10, self.roadelem_pos5[1] + 30)

        self.roadelemrect5.inflate_ip(-40, -50)



    def loadingroadelem6(self):
        
        image = self.roadelem6[self.theroadelem6]

        self.display_surface.blit(image, (self.roadelem_pos6))     
       
    def roadelemmovement6(self):
        target6 = pygame.math.Vector2(self.roadelem_ENDpos6)
        roadelempos6 = pygame.math.Vector2(self.roadelem_pos6)
        min_d = 5
        

        distance6 = roadelempos6.distance_to(target6)


        
        if distance6 > min_d :
                    direction = (target6 - roadelempos6)/ distance6 

                    newroadelempos6 = roadelempos6 + direction *  min(self.roadelemspeed6, distance6) 

                    self.roadelem_pos6 = newroadelempos6 

                    self.roadelemrect6.topleft = (self.roadelem_pos6[0] + 10, self.roadelem_pos6[1] + 30)

        if distance6 <= min_d  :              
            self.nextroadelem6() 
         
    def nextroadelem6(self):
        self.theroadelem6 = random.choices(list(self.roadelem6.keys()), weights = [2.25, 2.25, 2.25, 2.25, 1]) [0] #random obsta
    
        self.roadelem_pos6 = (1900, 650)
        self.roadelem_ENDpos6 = ( -420, 650)


        image = self.roadelem[self.theroadelem]
    
        self.loadingroadelem6()

        
        self.roadelemrect6 = self.roadelem6[self.theroadelem6].get_rect()
        self.roadelemrect6.topleft = (self.roadelem_pos6[0] + 10, self.roadelem_pos6[1] + 30)

        self.roadelemrect6.inflate_ip(-40, -50)



    def run (self,  accelerating, speed):
            
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect, 2) 
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect2, 2)
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect3, 2)
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect4, 2)
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect5, 2)
            pygame.draw.rect(self.display_surface, (255,0,0), self.roadelemrect6, 2)
            

            self.loadingroadelem()
            self.roadelemmovement()

            self.loadingroadelem2()
            self.roadelemmovement2()

            self.loadingroadelem3()
            self.roadelemmovement3()

            self.loadingroadelem4()
            self.roadelemmovement4()

            self.loadingroadelem5()
            self.roadelemmovement5()

            self.loadingroadelem6()
            self.roadelemmovement6()

            if self.roadelemrect.colliderect(self.player_rect):
                if self.theroadelem == "car_1" or self.theroadelem == "car_2" :
                    self.hit_car = True
                if self.theroadelem == "white_van":
                    self.hit_van = True
                if self.theroadelem == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem == "coins":
                    self.hit_coin = True
                self.nextroadelem()  

            elif self.roadelemrect2.colliderect(self.player_rect):
                if self.theroadelem2 == "car_1" or self.theroadelem2 == "car_2" :
                    self.hit_car = True
                if self.theroadelem2 == "white_van":
                    self.hit_van = True
                if self.theroadelem2 == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem2 == "coins":
                    self.hit_coin = True
                self.nextroadelem2()  

            elif self.roadelemrect3.colliderect(self.player_rect):
                if self.theroadelem3 == "car_1" or self.theroadelem3 == "car_2" :
                    self.hit_car = True
                if self.theroadelem3 == "white_van":
                    self.hit_van = True
                if self.theroadelem3 == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem3 == "coins":
                    self.hit_coin = True
                self.nextroadelem3()  
                    
            elif self.roadelemrect4.colliderect(self.player_rect):
                if self.theroadelem4 == "car_1" or self.theroadelem4 == "car_2" :
                    self.hit_car = True
                if self.theroadelem4 == "white_van":
                    self.hit_van = True
                if self.theroadelem4 == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem4 == "coins":
                    self.hit_coin = True
                self.nextroadelem4()  

            elif self.roadelemrect5.colliderect(self.player_rect):
                if self.theroadelem5 == "car_1" or self.theroadelem5 == "car_2" :
                    self.hit_car = True
                if self.theroadelem5 == "white_van":
                    self.hit_van = True
                if self.theroadelem5 == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem5 == "coins":
                    self.hit_coin = True
                self.nextroadelem5()  

            elif self.roadelemrect6.colliderect(self.player_rect):
                if self.theroadelem6 == "car_1" or self.theroadelem6 == "car_2" :
                    self.hit_car = True
                if self.theroadelem6 == "white_van":
                    self.hit_van = True
                if self.theroadelem6 == "Blue_truck":
                    self.hit_truck = True
                if self.theroadelem6 == "coins":
                    self.hit_coin = True
                self.nextroadelem6()   
            else:
                self.hit_truck = False
                self.hit_car = False
                self.hit_van = False
                self.hit_coin = False

            
            #formula for speed and roadelem to be linked, same with bgelem
            self.roadelemspeed = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed = self.roadelemspeed
            self.roadelemspeed = (5 + (speed - 2) * (20/63)) + self.roadelemspeed

            self.roadelemspeed2 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed2 = self.roadelemspeed2
            self.roadelemspeed2 = (5 + (speed - 2) * (20/63)) + self.ogroadelemspeed2

            self.roadelemspeed3 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed3 = self.roadelemspeed3
            self.roadelemspeed3= (5 + (speed - 2) * (20/63)) + self.ogroadelemspeed3

            self.roadelemspeed4 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed4 = self.roadelemspeed4
            self.roadelemspeed4 = (5 + (speed - 2) * (20/63)) + self.ogroadelemspeed4

            self.roadelemspeed5 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed5 = self.roadelemspeed5
            self.roadelemspeed5 = (5 + (speed - 2) * (20/63)) + self.ogroadelemspeed5

            self.roadelemspeed6 = random.choices(self.roadelemspeeds, weights = [5, 0.5, 0.5, 0.5, 0.5, 2, 1 ]) [0]
            self.ogroadelemspeed6 = self.roadelemspeed6
            self.roadelemspeed6 = (5 + (speed - 2) * (20/63)) + self.ogroadelemspeed6 



            

            
            