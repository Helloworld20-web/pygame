import pygame
import random

pygame.init()

#Set up events for change color and exiting when space key is pressed
SPRITECHANGECOLOR = pygame.USEREVENT + 1
DIE = pygame.USEREVENT + 2

WIDTH,HEIGHT = 800,700 #Variables for screen size

#Background color
WHITE = pygame.Color('white')

#Player Color
GREEN = pygame.Color('green')
BLUE = pygame.Color('blue')

#"Enemy Color"
RED = pygame.Color('red')
BLACK = pygame.Color('black')
YELLOW = pygame.Color('yellow')
ORANGE = pygame.Color('orange')
DARKRED = pygame.Color("darkred")
DARKBLUE = pygame.Color("darkblue")
DARKYELLOW = pygame.Color(186, 142, 35)
DARKORANGE = pygame.Color('darkorange')
DARKGREEN = pygame.Color("darkgreen")



ascreen = pygame.display.set_mode((WIDTH,HEIGHT))#Setting Screen
pygame.display.set_caption("This is kinda a game")#Title

class Sprite(pygame.sprite.Sprite):
    #Creates the shapes
    def __init__(self, color, width, height, x, y, controlled=False, controlled2=False):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        
        #Variable to check if shape is controllable
        self.iscontrolled = controlled
        self.iscontrolled2 = controlled2
        
        #No need to check for controlled2
        if not controlled:
            self.velocity = [random.choice([-3, 3]), random.choice([-3, 3])]

        #Create Variable howmanybounces for later use
        self.howmanybounces = 0

    def update(self, keys=None):
        if self.iscontrolled:
            #First Player Controls
            if keys[pygame.K_LEFT]:
                self.rect.x -= 3
            if keys[pygame.K_RIGHT]:
                self.rect.x += 3
            if keys[pygame.K_UP]:
                self.rect.y -= 3
            if keys[pygame.K_DOWN]:
                self.rect.y += 3

            #Space key just kills your game
            if keys[pygame.K_SPACE]:
                pygame.event.post(pygame.event.Event(DIE))
        
        elif self.iscontrolled2:
            if keys[pygame.K_a]:
                self.rect.x -= 3
            if keys[pygame.K_d]:
                self.rect.x += 3
            if keys[pygame.K_w]:
                self.rect.y -= 3
            if keys[pygame.K_s]:
                self.rect.y += 3

        else:
            #If not controlled bounce
            self.rect.x += self.velocity[0]
            self.rect.y += self.velocity[1]
            
            #When bounced add howmanybounces to 1
            if self.rect.left <= 0 or self.rect.right >= WIDTH:
                self.velocity[0] = -self.velocity[0]
                self.howmanybounces += 1
            if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
                self.velocity[1] = -self.velocity[1]
                self.howmanybounces += 1
            
            #If howmanybounces is higher than 5 change all sprite colors (not background)
            if self.howmanybounces > 5:
                pygame.event.post(pygame.event.Event(SPRITECHANGECOLOR))
                self.howmanybounces = 0
    
    #Shuffles color to all sprites
    def shuffle_color(self):
        self.image.fill(random.choice([GREEN, BLUE, BLACK, RED, YELLOW, ORANGE, DARKBLUE, DARKRED, DARKYELLOW, DARKGREEN, DARKORANGE]))

#Make Sprite Group
every_sprite = pygame.sprite.Group()

#Player Sprite
player = Sprite(GREEN, 40, 40, 50, HEIGHT - 60, controlled=True)
player2 = Sprite(BLUE, 40, 40, 500, HEIGHT - 60, controlled2=True)

#"Enemy Sprite"
enemy = Sprite(BLACK, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy2 = Sprite(RED, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy3 = Sprite(YELLOW, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy4 = Sprite(DARKBLUE, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy5 = Sprite(DARKRED, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy6 = Sprite(DARKYELLOW, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy7 = Sprite(DARKGREEN, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy8 = Sprite(ORANGE, 40, 40, random.randint(100, 500), random.randint(50, 300))
enemy9 = Sprite(DARKORANGE, 40, 40, random.randint(100, 500), random.randint(50, 300))

#Add Player and Enemy Sprites
every_sprite.add(player)
every_sprite.add(player2)
every_sprite.add(enemy)
every_sprite.add(enemy2)
every_sprite.add(enemy3)
every_sprite.add(enemy4)
every_sprite.add(enemy5)
every_sprite.add(enemy6)
every_sprite.add(enemy7)
every_sprite.add(enemy8)
every_sprite.add(enemy9)

#Make game actually game
theclockisticking = pygame.time.Clock()
gaming = True

while gaming:
    #if x button pressed game die
    for event in pygame.event.get():
        #Made it so that if it detects event "DIE" it stops the game
        if event.type == pygame.QUIT or event.type == DIE:
            gaming = False
        
        elif event.type == SPRITECHANGECOLOR:
            player.shuffle_color()
            
            player2.shuffle_color()
            
            enemy.shuffle_color()

            enemy2.shuffle_color()
            
            enemy3.shuffle_color()
            
            enemy4.shuffle_color()

            enemy5.shuffle_color()

            enemy6.shuffle_color()

            enemy7.shuffle_color()

    keys = pygame.key.get_pressed()
    
    every_sprite.update(keys)

    ascreen.fill(WHITE)
    every_sprite.draw(ascreen)
    pygame.display.flip()

    #Note: If you set it into a higher number silly things will happen
    theclockisticking.tick(60)

