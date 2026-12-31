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

        self.colorbutton_start = self.colorbutton
       
        self.colorbutton_quit = self.colorbutton
        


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

       
        self.display_surface.blit (start_text, start_rect)
       
        self.display_surface.blit (quit_text, quit_rect)
        

        self.mouse_alligned_start = start_rect.collidepoint((mouse_X, mouse_Y)) 
       
        self.mouse_alligned_quit = quit_rect.collidepoint((mouse_X, mouse_Y)) 
        
    
    def button_highlights(self):
        if self.mouse_alligned_start :
            self.colorbutton_start = "white"
        else:
            self.colorbutton_start = self.colorbutton 

        if self.mouse_alligned_quit :
            self.colorbutton_quit = "white"
        else:
            self.colorbutton_quit = self.colorbutton

    def buttonfunctions(self):
        if self.mouse_alligned_start and self.clicking == True:
            from game import Game
            game = Game ()
            game.run()     
            pygame.quit() 

        elif self.mouse_alligned_quit and self.clicking == True:
            self.running = False
            pygame.quit()
            sys.exit(1)

     
            
                    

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

          


            pygame.display.update()                
                
menu = Menu()
menu.runmenu()  

pygame.quit()                



