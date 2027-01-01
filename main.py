from config import  *
import json


class Menu :
    def __init__(self):
        pygame.init() 
        
        self.display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Main_Menu")

        self.menubg = pygame.image.load(os.path.join(BASE_DIR, 'data', 'Images', 'mainmenu.png')).convert_alpha()
        self.menubg = pygame.transform.scale(self.menubg,(WINDOW_WIDTH, WINDOW_HEIGHT ))

        self.running = True
       
        self.display_surface.fill('yellow')

        self.colorbutton = "yellow"

        if not os.path.exists("savefile.json") or os.path.getsize("savefile.json") == 0:
            with open("savefile.json", "w") as f :  
                    json.dump({"Gamemode": "Endless Gamemode",
                                "HIGH_SCORE": 0, 
                                "COINS" : 0}, f)

        if os.path.exists("savefile.json"):
            with open("savefile.json", "r") as savedata :
                    data = json.load(savedata)

                    self.gamemode = data["Gamemode"]

        self.colorbutton_start = self.colorbutton
       
        self.colorbutton_quit = self.colorbutton
        
        self.colorbutton_gamemode = self.colorbutton

    def menubuttons(self):

        mouse_X, mouse_Y = pygame.mouse.get_pos()

        font = pygame.font.Font(None, 100)
        start_text = font.render(f"Start", True, self.colorbutton_start)
        start_rect = start_text.get_rect(
            center = (WINDOW_WIDTH//2 + 350,
                    WINDOW_HEIGHT//2 - 100)
        )

        font = pygame.font.Font(None, 100)
        quit_text = font.render(f"Quit", True, self.colorbutton_quit)
        quit_rect = quit_text.get_rect(
            center = (WINDOW_WIDTH//2 + 350,
                    WINDOW_HEIGHT//2 + 50)
        )

        font = pygame.font.Font (None, 55)
        gamemode_text = font.render(f"GAMEMODE : {self.gamemode}", True, self.colorbutton_gamemode)
        gamemode_rect = gamemode_text.get_rect(
           topleft = (600,670)
        )
       
        self.display_surface.blit (start_text, start_rect)
       
        self.display_surface.blit (quit_text, quit_rect)

        self.display_surface.blit (gamemode_text, gamemode_rect)
        

        self.mouse_alligned_start = start_rect.collidepoint((mouse_X, mouse_Y)) 
       
        self.mouse_alligned_quit = quit_rect.collidepoint((mouse_X, mouse_Y)) 

        self.mouse_alligned_gamemode = gamemode_rect.collidepoint((mouse_X, mouse_Y)) 
        
    
    def button_highlights(self):
        if self.mouse_alligned_start :
            self.colorbutton_start = "white"
        else:
            self.colorbutton_start = self.colorbutton 

        if self.mouse_alligned_quit :
            self.colorbutton_quit = "white"
        else:
            self.colorbutton_quit = self.colorbutton

        if self.mouse_alligned_gamemode :
            self.colorbutton_gamemode = "white"
        else:
            self.colorbutton_gamemode = self.colorbutton

    def buttonfunctions(self):
        if self.mouse_alligned_start and self.clicking == True and self.gamemode == "Endless Gamemode":
            from endlessgame import EndlessGame
            game = EndlessGame()
            game.run()     
            pygame.quit() 

        elif self.mouse_alligned_start and self.clicking == True and self.gamemode == "Trip Gamemode":
            from tripgame import TripGame
            game = TripGame()
            game.run()     
            pygame.quit() 

        elif self.mouse_alligned_quit and self.clicking == True:
            self.running = False
            pygame.quit()
            sys.exit(1)

        elif self.mouse_alligned_gamemode and self.clicking == True and self.gamemode == "Endless Gamemode":
            self.gamemode = "Trip Gamemode"
            self.clicking = False

        elif self.mouse_alligned_gamemode and self.clicking == True and self.gamemode == "Trip Gamemode":
            self.gamemode = "Endless Gamemode"
            self.clicking = False
     
            
                    

    def runmenu(self):

        self.clicking = False

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    sys.exit(1)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                            self.clicking = True
                if event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1:
                            self.clicking = False

            self.display_surface.blit(self.menubg, (0,0))


            self.menubuttons()

            self.button_highlights()

            self.buttonfunctions()

            with open("savefile.json", "r") as savedata :
                data = json.load(savedata)

            data["Gamemode"] = self.gamemode

            with open("savefile.json", "w") as savedata :
                json.dump(data, savedata , indent = 4)



            pygame.display.update()                
                
menu = Menu()
menu.runmenu()  

pygame.quit()                



