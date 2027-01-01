from config import *
from sprites import Player
from bgelem import bgelems
from obstacles import obstac


class TripGame:
    def __init__(self):
        pygame.init()
        
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("RoadVenture_TripMode")

        self.clock = pygame.time.Clock()

        self.pos_index = 0
        self.losestate = False
        self.winstate = False
        self.breaking = False
        self.damaged = False
        self.pause= False
        self.clicking = False

        self.near_gasoline = False
        self.near_vulcanizing = False

        self.parkedGAS = False
        self.parkedVULCANIZING = False
        
        self.gasrefilling = False
        self.carfixing = False

        self.gasrate = [ 150, 10 ]

        self.speed = 2
       

        self.cardurability = 100
        
        self.fulltank_gas = 3500

        self.gas_amount = self.fulltank_gas 

        self.pauserect = pygame.Rect(1170,0, 200, 100)

        self.costforfixing = 0


        self.hit_truck = False
        self.hit_car = False
        self.hit_van = False
        self.collectedcoin = False

        self.ODO = 0

        self.accelerated = False

        self.pos_y = 220
        self.turnspeed = 5
        self.pos = ( 30, self.pos_y)

        self.distance = [300, 400, 500, 700, 1000, 1100]        
                
        self.distance = random.choices(self.distance , weights = [2, 2, 2, 2, 1, 1]) [0]


        self.player = Player((WINDOW_WIDTH//2 - 500, WINDOW_HEIGHT//2 + 100), [])

        if not os.path.exists("savefile.json") or os.path.getsize("savefile.json") == 0:
            with open("savefile.json", "w") as f :  
                    json.dump({"Gamemode": "Endless Gamemode",
                                "HIGH_SCORE": 0, 
                                "COINS" : 0}, f)

        if os.path.exists("savefile.json"):
            with open("savefile.json", "r") as savedata :
                    data = json.load(savedata)

                    self.coins = data["COINS"]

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

        self.pausebg = pygame.image.load(os.path.join (BASE_DIR, 'data', 'Images', 'pausemenu.png')).convert_alpha()
        self.pausebg = pygame.transform.scale( self.pausebg, (WINDOW_WIDTH, WINDOW_HEIGHT  ))
        

    def UI_elements(self):

        font = pygame.font.Font (None, 50)
        coins_text = font.render(f"{int(self.coins)}pesos ", True, "White")

        font = pygame.font.Font (None, 115)
        speed_text = font.render(f"{int(self.speed)}", True, "Brown")

        font = pygame.font.Font (None, 55)
        break_text = font.render("press SPACE to break", True, "Yellow")

        font = pygame.font.Font (None, 45)
        speeeed_text = font.render("kph", True, "Brown")

        font = pygame.font.Font (None, 35)
        self.stopovergas_text = font.render("Go TO GAS STATION?[E]", True, "Yellow")

        font = pygame.font.Font (None, 35)
        self.stopovervulcanizing_text = font.render("PARK HERE AT VULCANIZING?[E]", True, "Yellow")

        font = pygame.font.Font (None, 35)
        self.buygas_text = font.render(f"REFILL GAS? ({self.gasrate[1]} coins/L)[G]", True, "Yellow")

        font = pygame.font.Font (None, 35)
        self.buyvulcanizing_text = font.render(f"FIX CAR? ({self.costforfixing}coins)[G]", True, "Yellow")

        font = pygame.font.Font (None, 35)
        self.exit_text = font.render("EXIT?[Q]", True, "Yellow")

                        
        if not self.losestate and not self.pause: 
            self.display_surface.blit( coins_text, (100, 15))
            self.display_surface.blit( break_text, (20, 675))
            self.display_surface.blit( speed_text, (1180, 615))
            self.display_surface.blit( speeeed_text, (1200, 685))

            #distance barrrrrrrrrrrrrrrrrrrrrrrrrrrrr
                        
            distanceBar_width = 350
            distanceBar_height = 13
            duration =  self.ODO * 10
            fill_ratio = duration / self.distance
            fill_width = int(distanceBar_width * fill_ratio)


            distanceBar_bg_rect = pygame.Rect(480, 40, distanceBar_width, distanceBar_height)
            pygame.draw.rect(self.display_surface, (50, 50, 50), distanceBar_bg_rect, border_radius = 4)

            if fill_width > 0 :
                fill_rect = pygame.Rect(480, 40, fill_width, distanceBar_height)
                pygame.draw.rect(self.display_surface, (255, 0, 0), fill_rect, border_radius = 4)

            pygame.draw.rect(self.display_surface, (255, 255, 255), distanceBar_bg_rect, width=2, border_radius=4)

        
            #car durability barrrrrrrrrrrrrrrrrrrrrrrrrrrrr
            
            carDurabilityBar_width = 280
            carDurabilityBar_height = 13
            duration = self.cardurability
            fill_ratio = duration / 100
            fill_width = int(carDurabilityBar_width * fill_ratio)


            carDurabilityBar_bg_rect = pygame.Rect(870, 650, carDurabilityBar_width, carDurabilityBar_height)
            pygame.draw.rect(self.display_surface, (50, 50, 50), carDurabilityBar_bg_rect, border_radius = 4)

            if fill_width > 0 :
                fill_rect = pygame.Rect(870 + (carDurabilityBar_width - fill_width), 650, fill_width, carDurabilityBar_height)
                pygame.draw.rect(self.display_surface, (255, 0, 0), fill_rect, border_radius = 4)

            pygame.draw.rect(self.display_surface, (255, 255, 255), carDurabilityBar_bg_rect, width=2, border_radius=4)

            #car gas barrrrrrrrrrrrrrrrrrrrrrrrrrrrr
                        
            cargasBar_width = 330
            cargasBar_height = 13
            duration = self.gas_amount
            fill_ratio = duration / self.fulltank_gas
            fill_width = int(cargasBar_width * fill_ratio)


            cargasBar_bg_rect = pygame.Rect(820 , 690, cargasBar_width, cargasBar_height)
            pygame.draw.rect(self.display_surface, (50, 50, 50), cargasBar_bg_rect, border_radius = 4)

            if fill_width > 0 :
                fill_rect = pygame.Rect(820 + (cargasBar_width - fill_width), 690, fill_width, cargasBar_height)
                pygame.draw.rect(self.display_surface, (60, 90, 250), fill_rect, border_radius = 4)

            pygame.draw.rect(self.display_surface, (255, 255, 255), cargasBar_bg_rect, width=2, border_radius=4)

    def pausemenu(self):

            self.colorbutton = "white"

            self.colorbutton_quit = self.colorbutton
            self.colorbutton_resume = self.colorbutton
            self.colorbutton_return = self.colorbutton
                
            clicking = False
            returning = False 
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        clicking = True
                if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE :
                                returning = True


            menupause = pygame.Rect(0, 0, 400, 550)
            menupause.center = (
                    WINDOW_WIDTH // 2,
                    WINDOW_HEIGHT // 2
            )

           

            self.pausebg_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            self.pausebg_dark.fill ((0, 0, 0, 100))
            self.display_surface.blit(self.pausebg_dark, (0,0))

            pygame.draw.rect(self.display_surface,(0, 0, 15), menupause, border_radius = 20)

            self.display_surface.blit( self.pausebg, (0,0))
            mouse_X, mouse_Y = pygame.mouse.get_pos()
            
            font = pygame.font.Font(None, 100)
            quit_text = font.render(f"Quit", True, self.colorbutton_quit)
            quit_rect = quit_text.get_rect(center =
                                                (600,630)
                                        )

            font = pygame.font.Font(None, 100)
            return_text = font.render("Return", True, self.colorbutton_return)
            return_rect = return_text.get_rect(center =
                                                (600,430)
                                        )

            font = pygame.font.Font(None, 90)
            resume_text = font.render(f"Resume", True, self.colorbutton_resume)
            resume_rect = resume_text.get_rect(center =
                                                (600,230)
                                        )


            mouse_alligned_resume = resume_rect.collidepoint((mouse_X, mouse_Y))
            mouse_alligned_quit = quit_rect.collidepoint((mouse_X, mouse_Y))
            mouse_alligned_return = return_rect.collidepoint((mouse_X, mouse_Y))

            if mouse_alligned_resume :
                self.colorbutton_resume = "yellow"
            else:
                self.colorbutton_resume = "white"

            if mouse_alligned_quit :
                self.colorbutton_quit = "yellow"
            else:
                self.colorbutton_quit = "white"

            if mouse_alligned_return :
                self.colorbutton_return = "yellow"
            else:
                self.colorbutton_return = "white"
            

            quit_text = font.render(f"Quit", True, self.colorbutton_quit)
            resume_text = font.render(f"Resume", True, self.colorbutton_resume)
            return_text = font.render("Return", True, self.colorbutton_return)

            self.display_surface.blit(resume_text, resume_rect)
            self.display_surface.blit(quit_text, quit_rect)
            self.display_surface.blit(return_text, return_rect)
            

            if mouse_alligned_resume and clicking == True :
                self.pause = False

            if mouse_alligned_return and clicking == True :
                from main import Menu
                menu = Menu()
                menu.runmenu()  
                pygame.quit() 


            if mouse_alligned_quit and clicking == True  :
                self.running = False
                
    def lose(self):
            
        clicking = False
        
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        clicking = True

        self.losetransparent_dark = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        self.losetransparent_dark.fill ((40, 0, 0, 120))
        self.display_surface.blit(self.losetransparent_dark, (0,0))

        LOSEdow = pygame.image.load(os.path.join(BASE_DIR,'data', 'Images', 'LoseDow.png')).convert_alpha()
        LOSEdow = pygame.transform.scale(LOSEdow, (1000, 500))

        mouse_X, mouse_Y = pygame.mouse.get_pos()


        font = pygame.font.Font(None, 50)
        retry_text = font.render(f"Retry", True, "Red")
        retry_rect = retry_text.get_rect(center =
                                        (650,510)
                                    )

           
        self.display_surface.blit( LOSEdow, (150,120))

        
        self.display_surface.blit (retry_text, retry_rect)

        
        mouse_alligned_retry = retry_rect.collidepoint((mouse_X, mouse_Y))   

        if mouse_alligned_retry and clicking == True :
                pygame.quit()
                gamee = TripGame()
                gamee.run()        
  

        pygame.display.update()

    def run(self):
        
        bgelemss = bgelems(self.display_surface, self.player.rect)
        obss = obstac(self.display_surface, self.player.rect)
    
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(1)


                if event.type == pygame.KEYDOWN:


                    if (event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT) and (not self.parkedGAS and not self.parkedVULCANIZING) :
                        self.accelerated = True

                    if event.key == pygame.K_SPACE :
                        self.breaking = True

                    if event.key == pygame.K_ESCAPE and not self.pause:
                            self.pause = True
                    elif event.key == pygame.K_ESCAPE and self.pause:
                            self.pause = False  

                    if event.key == pygame.K_e :
                        if self.near_gasoline:
                            self.parkedGAS = True  
                        elif self.near_vulcanizing:
                            self.parkedVULCANIZING = True
                        else:
                            self.parkedGAS = False
                            self.parkedVULCANIZING = False

                    if self.parkedVULCANIZING :
                        if event.key == pygame.K_g :
                            self.cardurability = 100
                            self.coins -= self.costforfixing
                        if event.key == pygame.K_q and self.parkedVULCANIZING:
                            self.parkedVULCANIZING = False
                            self.breaking = False
                                    


                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                        self.accelerated = False

                    if event.key == pygame.K_SPACE:
                        self.breaking = False


                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        self.clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                        self.clicking = False

            #the turning mechanism 
            keys = pygame.key.get_pressed()
            
            if keys[pygame.K_d] and not self.pos_y >= 650 :
                self.pos_y += self.turnspeed
            elif keys[pygame.K_a] and not self.pos_y <= 220 :
                self.pos_y -= self.turnspeed

            if self.parkedGAS :
                if keys[pygame.K_g] :
                    self.gas_amount += self.gasrate[0]
                    self.coins -= self.gasrate[1]
                if keys[pygame.K_q] and self.parkedGAS:
                    self.parkedGAS = False
                    self.breaking = False
           
        
            self.pos = (30, self.pos_y)

            #=============================

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            dt = self.clock.tick() / 1000

            mouse_alligned_pauseopen = self.pauserect.collidepoint((mouse_X, mouse_Y))



            self.display_surface.fill ((15, 25, 60))

            self.display_surface.blit(self.bg, (0,0))
            self.display_surface.blit(self.midg, (0,0))
            self.display_surface.blit(self.road, (0,100))
             
            
            if not self.losestate and not self.pause :
                bgelemss.run( self.accelerated, self.speed)
                obss.run( self.accelerated, self.speed)
                
            #collision logucsssssssssss===============
            if obss.hit_truck:
                if not self.hit_truck:
                    self.cardurability -= 75
                    self.hit_truck = True
                obss.hit_truck = False
                self.damaged = True

            elif obss.hit_car:
                if not self.hit_car:
                    self.cardurability -= 10
                    self.hit_car = True
                obss.hit_car = False
                self.damaged = True

            elif obss.hit_van:
                if not self.hit_van :
                    self.cardurability -= 30
                    self.hit_van = True
                obss.hit_van = False
                self.damaged = True

            elif obss.hit_coin:
                if not self.collectedcoin :
                    self.coins += 1
                    self.collectedcoin = True
                obss.hit_coin = False

            else:
                self.hit_truck = False
                self.hit_car = False
                self.hit_van = False
                self.damaged = False
                self.collectedcoin = False


            if self.cardurability >= 90:
                self.costforfixing = 5
            elif self.cardurability >= 80:
                self.costforfixing = 8
            elif self.cardurability >= 70:
                self.costforfixing = 10
            elif self.cardurability >= 60:
                self.costforfixing = 14
            elif self.cardurability >= 50:
                self.costforfixing = 18
            elif self.cardurability >= 40:
                self.costforfixing = 21
            elif self.cardurability >= 30:
                self.costforfixing = 26
            elif self.cardurability >= 20:
                self.costforfixing = 29
            elif self.cardurability >= 10:
                self.costforfixing = 30
            else:
                self.costforfixing = 35
            

            if bgelemss.near_gasoline:
                self.near_gasoline = True
            elif bgelemss.near_vulcanizing:
                self.near_vulcanizing = True
            else:
                self.near_gasoline = False
                self.near_vulcanizing = False

            if self.near_gasoline and not self.parkedGAS:
                self.display_surface.blit(self.stopovergas_text, (bgelemss.bgelemrect.x + 50, bgelemss.bgelemrect.y))
            elif self.near_vulcanizing and not self.parkedVULCANIZING:
                self.display_surface.blit(self.stopovervulcanizing_text, (bgelemss.bgelemrect.x + 50, bgelemss.bgelemrect.y))

            if self.parkedGAS:
                self.pos = ( 30, 160)
                bgelemss.bgelemspeed = 0
                self.speed = 0
                self.breaking = True
                self.display_surface.blit(self.buygas_text, (bgelemss.bgelemrect.x + 50, bgelemss.bgelemrect.y - 50))
                self.display_surface.blit(self.exit_text, (bgelemss.bgelemrect.x + 90, bgelemss.bgelemrect.y + 30))

            if self.parkedVULCANIZING:
                self.pos = ( 30, 160)
                bgelemss.bgelemspeed = 0
                self.speed = 0
                self.breaking = True
                self.display_surface.blit(self.buyvulcanizing_text, (bgelemss.bgelemrect.x + 50, bgelemss.bgelemrect.y - 50))
                self.display_surface.blit(self.exit_text, (bgelemss.bgelemrect.x + 90, bgelemss.bgelemrect.y + 30))

            

            #lose
            if self.cardurability <= 0:
                self.losestate = True
            else:
                self.losestate = False



            #acceleration
            if self.accelerated :
                self.gas_amount -= 1
                self.speed = min(self.speed + 0.35 , 65 )
            elif not self.accelerated :
                self.speed =  max(self.speed - 0.08, 2)


            #breaking
            if self.breaking: #breking system that follow momentum,if you have hgher speed harder to stop vice versa
                if self.speed >= 50:
                    self.speed = max(self.speed - 0.60, 2)
                elif self.speed >= 40:
                    self.speed = max(self.speed - 0.90, 2)
                elif self.speed >= 30:
                    self.speed = max(self.speed - 1.40, 2)
                elif self.speed >= 20:
                    self.speed = max(self.speed - 1.60, 2)
                elif self.speed >= 10:
                    self.speed = max(self.speed - 2, 2) 


            #turning speed and gas and score system
            if self.speed >= 50:
                self.turnspeed = 30
                self.gas_amount -= 3

                if not self.parkedGAS and not self.parkedVULCANIZING:
                    self.ODO += dt * 4

            elif self.speed >= 40:
                self.turnspeed = 25
                self.gas_amount -= 2.5

                if not self.parkedGAS and not self.parkedVULCANIZING:
                    self.ODO += dt * 4.5

            elif self.speed >= 30:
                self.turnspeed = 20
                self.gas_amount -= 2

                if not self.parkedGAS and not self.parkedVULCANIZING:
                    self.ODO += dt * 4

            elif self.speed >= 20:
                self.turnspeed = 15
                self.gas_amount -= 1.5

                if not self.parkedGAS and not self.parkedVULCANIZING:
                    self.ODO += dt * 3

            elif self.speed >= 10:
                self.turnspeed = 10
                self.gas_amount -= 1

                if not self.parkedGAS and not self.parkedVULCANIZING:
                    self.ODO += dt * 2

            elif self.speed >= 2:
                self.turnspeed = 5

                if not self.parkedGAS and not self.parkedVULCANIZING  :
                    self.gas_amount -= 0.5
                    self.ODO += dt * 1.5
                    

            
            print (self.ODO)



            #effects
            if self.damaged : 
                self.damaged_effect = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.damaged_effect.fill ((100, 0, 0, 100))
                self.display_surface.blit(self.damaged_effect, (0,0))
                self.damaged = False

            if self.accelerated: 
                self.acceleration_effect = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
                self.acceleration_effect.fill ((185, 230, 250, 40))
                self.display_surface.blit(self.acceleration_effect, (0,0))


                
            #others
            if mouse_alligned_pauseopen and self.clicking == True and not self.pause  :
                self.pause = True
                self.clicking = False

            elif mouse_alligned_pauseopen and self.clicking == True and self.pause  :
                self.pause = False
                self.clicking = False

            if self.losestate:
                self.lose()


        
            self.player.rect.topleft = self.pos

            pygame.draw.rect(self.display_surface, (255,0,0), self.player.rect, 2) 

     
            if not self.losestate and not self.pause :
                self.display_surface.blit ( self.player.image , self.pos)
                self.display_surface.blit(self.ui, (0,0))

            self.UI_elements()

            if self.pause:
                self.pausemenu()
                self.speed = 0

            #save

            with open("savefile.json", "r") as savedata :
                data = json.load(savedata)

            data["COINS"] = self.coins
            

            with open("savefile.json", "w") as savedata :
                json.dump(data, savedata , indent = 4)


            dt = self.clock.tick() / 1000

            mouse_X, mouse_Y = pygame.mouse.get_pos()

            pygame.display.update()


gamee = TripGame()
gamee.run()
pygame.quit()
