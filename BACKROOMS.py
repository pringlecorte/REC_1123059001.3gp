## THIS IS STILL A WORK IN PROGRESS. WORKING CODE IS MY OTHER ONE BUT ITS MORE UNOPTIMZED (well duh, obv it is)
import pygame, time, math, sys, random
pygame.init()


WIDTH = 31
HEIGHT = 31
FOV = RES = MULTIPLAYER = MINIGAME_NUMBER = PROJECTED_RAYS = 0

TILE_SIZE = 64
MAP_NUM = 1


FINISHED = False

## DESIGN AND MENU!!!
def typewrite(text, timing_per_letter, padding):
    for letter in text:
        print(letter, end='', flush=True)
        time.sleep(timing_per_letter)
    print(""*padding)

def typewrite_list(list, timing_per_letter, timing_per_text, padding):
    for text in list:
        for letter in text:
            print(letter, end='', flush=True)
            time.sleep(timing_per_letter)
        time.sleep(timing_per_text)
        print()
    print(""*padding)




def Menu(WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER):
    WIDTH = HEIGHT = 0
    while WIDTH == 0:
        WIDTH = input("'How wide would my memory replay need to be to remember his name..?' (Screen WIDTH [10-30]): ")
        if not WIDTH.isdigit() or not(10<=int(WIDTH)<=30):
            print("Do you not want me to remember...")
            print()
            WIDTH = 0
    WIDTH = int(WIDTH)
    print()
    while HEIGHT == 0:
        HEIGHT = input("'How tall would my memory replay need to be to remember his name..?' (Screen HEIGHT [10-15]: ")
        if not HEIGHT.isdigit() or not(10<=int(HEIGHT)<=15):
            print("Do you not want me to remember...")
            print()
            HEIGHT = 0
    HEIGHT = int(HEIGHT)
    print()
    while FOV == 0:
        FOV = input("'How narrow was my vision when I still had him...'(FOV, [60-180], smaller is narrower view): ")
        if not FOV.isdigit() or not(60<=int(FOV)<=180):
            print("Did I really taking him for granted..")
            print()
            FOV = 0
    FOV = int(FOV)
    
    print()
    while RES == 0:
        RES =  input("'How vivid does my memory need to be to remember your name...'(RES, [1-5]. Smaller is more defined): ")
        
        try:
            RES = float(RES)
            break
        except ValueError:
            print("Did I forget to take my meds again...why is everything so blocky?")
            print()
            RES = 0
            continue

        if RES.isalpha() or not(0<float(RES)<=5):
            print("Did I forget to take my meds again...why is everything so blocky?")
            print()
            RES = 0
        

    print()
    while MULTIPLAYER == 0:
        MULTIPLAYER = input("Does...does my memory involve..'him'? (number people playing [1-2]. 2 Players required for Narrative Story (Don't worry, you can play Multiplayer with only yourself but it's gonna take longer, trust)): ")
        if not MULTIPLAYER.isdigit() or not(1<=int(MULTIPLAYER)<=2):
            print("My mind can't handle that much...")
            print()
            MULTIPLAYER = 0

    if MULTIPLAYER == '2':
        MULTIPLAYER = True
    else:
        MULTIPLAYER = False

    #basics = '[SYSTEM]: To move around, press WASD/Arrow Key. If playing on MULTIPLAYER, player "Stella" is on the left, and player "cloverforever0905" on the right'
    #typewrite(basics, 0.04, 2)

    PROJECTED_RAYS = FOV//RES
    if PROJECTED_RAYS == 0:
        PROJECTED_RAYS = 1
    
    PROJECTED_RAYS = int(PROJECTED_RAYS)
    return WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER



class Map:
    def __init__(self):
        self.TIME = 0
        self.CHANGE = False
        self.map1 = [
            [1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1],
            [1, 2, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 1, 1, 0, 2, 1, 2, 0, 2, 1, 0, 0, 0, 0, 0, 1, 2, 1, 2, 0, 0, 2, 2, 1],
            [1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
            [2, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 2, 2, 1],
            [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1],
            [2, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 2, 2, 1],
            [1, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1],
            [1, 2, 2, 0, 1, 1, 1, 1, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1],
            [1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 0, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1],
            [1, 2, 2, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1],
            [1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 2, 2, 0, 0, 1, 1, 1, 1, 1, 1, 0, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        self.map2 = [
            [1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 1],
            [1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1],
            [2, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 2, 2, 1],
            [1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [2, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 1, 0, 2, 2, 1],
            [1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
            [1, 2, 0, 0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1],
            [1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 2, 0, 0, 0, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 2, 0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 1, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
        self.map3 = [
            [1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 1],
            [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 2, 2, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 2, 2, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 0, 0, 2, 0, 2, 1, 2, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],    
        ]
        
        self.maps = {
            1:self.map1,
            2:self.map2,
            3:self.map3
        }
        global mapnum
    def wall_at(self,x,y):
        return self.maps[MAP_NUM][int(y//TILE_SIZE)][int(x//TILE_SIZE)] != 0 

    def D_MAP(self):
        for row in range(len(self.maps[MAP_NUM])):
            for col in range(len(self.maps[MAP_NUM][row])):
                if self.maps[MAP_NUM][row][col] == 0:
                    self.COLOR = (20, 20, 20)
                elif self.maps[MAP_NUM][row][col] == 1:
                    self.COLOR = (255, 255, 255)
                elif self.maps[MAP_NUM][row][col] == 2:
                    self.COLOR = (255, 20, 20)

                pygame.draw.rect(SCREEN, self.COLOR, (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE))
    
    def EDIT(self, player):
        for row in range(len(self.maps[MAP_NUM])):
            for col in range(len(self.maps[MAP_NUM][row])):
                self.TIME += 0.5

                
                if self.TIME % random.randint(500, 1000) == random.randint(500, 1000):
                    self.CHANGE = not self.CHANGE

                if self.CHANGE:
                    if -math.cos(player.PLAYER_DIRECTION) > 0: ## facing right
                        if col < player.x//TILE_SIZE:
                            if math.sin(player.PLAYER_DIRECTION) > 0: ## facing up
                                if row > player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] = random.randint(0, 2)                        
                    
                            else:
                                if row < player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] = random.randint(0, 2)  

                    else:
                        if col > player.x//TILE_SIZE:
                            if math.sin(player.PLAYER_DIRECTION) > 0: ## facing up
                                if row > player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] = random.randint(0, 2)                        
                    
                            else:
                                if row < player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] = random.randint(0, 2)  





                
                

map = Map()

class Player:
    def __init__(self, x, y, max_speed, length, name):
        self.x = x
        self.y = y

        self.name = name

        self.next_x = x
        self.next_y = y

        self.TOP_SPEED = max_speed
        self.MOVEMENT_SPEED = 0

        self.PLAYER_DIRECTION = math.radians(90)
        self.PLAYER_TURN_SPEED = 1.5 * (math.pi/180)

        self.PLAYER_LENGTH = length

        self.LEFT_RIGHT = 0 # -1 is left, 0 is none, 1 is right

        self.map = map

    def PLAYER_CONTROLS(self):
        self.LEFT_RIGHT = 0
        dx, dy = pygame.mouse.get_rel()
        self.CURSOR_SWISH = math.radians(math.sqrt(abs(dx)) * 2)

        print(self.CURSOR_SWISH)

        key = pygame.key.get_pressed()

        if key[pygame.K_a]:
            self.LEFT_RIGHT = -1

            if key[pygame.K_a]:
                self.PLAYER_DIRECTION -= 0.009
        

        if key[pygame.K_d]:
            self.LEFT_RIGHT = 1

            if key[pygame.K_s] and key[pygame.K_d]:
                self.PLAYER_DIRECTION += 0.009

        if key[pygame.K_s]:
            if self.MOVEMENT_SPEED <= self.TOP_SPEED:             
                self.MOVEMENT_SPEED += 0.04
        else:
            if self.MOVEMENT_SPEED > 0:                
                self.MOVEMENT_SPEED -= 0.04

        if key[pygame.K_w]:
            if self.MOVEMENT_SPEED >= -self.TOP_SPEED:                
                self.MOVEMENT_SPEED -= 0.04
        else:
            if self.MOVEMENT_SPEED < 0:
                self.MOVEMENT_SPEED += 0.005

        if dx < 0:
            self.LEFT_RIGHT = -1
        else:
            self.LEFT_RIGHT = 1
        
        self.next_x = self.x + self.MOVEMENT_SPEED * math.cos(self.PLAYER_DIRECTION)
        self.next_y = self.y + self.MOVEMENT_SPEED * math.sin(self.PLAYER_DIRECTION)
        
        if not(self.map.wall_at(self.next_x, self.next_y) or self.map.wall_at(self.next_x + self.PLAYER_LENGTH, self.next_y) or self.map.wall_at(self.next_x, self.next_y + self.PLAYER_LENGTH) or self.map.wall_at(self.next_x + self.PLAYER_LENGTH, self.next_y + self.PLAYER_LENGTH)):
            self.x = self.next_x
            self.y = self.next_y

        else:
            self.MOVEMENT_SPEED *= -0.5

        self.PLAYER_DIRECTION += self.CURSOR_SWISH * self.LEFT_RIGHT

        self.x, self.y = self.next_x, self.next_y


    def DRAW(self):
        pygame.draw.rect(SCREEN, (0, 255, 255), (self.x, self.y, self.PLAYER_LENGTH, self.PLAYER_LENGTH))


class Raycaster():
    def __init__(self, color, player_id):
        self.proxy = player_id
        self.map = map

        self.RAY_COUNT = PROJECTED_RAYS
        self.MIDPOINT = HEIGHT * TILE_SIZE/2

        self.THRESHOLD = 150
    def RayRenderer(self, color):
        self.ANGLE = math.radians(-FOV//2) 
        self.RAY_POSITION = 0

        # HORIZONTAL INTERSECTION

        self.START_X = self.FINAL_X = self.proxy.x + self.proxy.PLAYER_LENGTH/2
        self.START_Y = self.FINAL_Y = self.proxy.y + self.proxy.PLAYER_LENGTH/2

        self.PLAYER_ANGLE = math.degrees(self.proxy.PLAYER_DIRECTION)
        
        
        for ray in range(self.RAY_COUNT):
            self.HORIZONTAL_DIR = -math.cos(self.ANGLE + self.proxy.PLAYER_DIRECTION)
            self.VERTICAL_DIR = math.sin(self.ANGLE + self.proxy.PLAYER_DIRECTION)

            self.RANDOM_KID = math.tan(self.ANGLE + self.proxy.PLAYER_DIRECTION)
            
            self.COLOR = 1

            if self.VERTICAL_DIR > 0: ## if facing up
                self.Y_EXTRA = -(self.START_Y % TILE_SIZE) - 0.000000001
            else:
                self.Y_EXTRA = TILE_SIZE - (self.START_Y % TILE_SIZE)
            
            if self.HORIZONTAL_DIR > 0: # if facing right
                self.X_EXTRA = abs(self.Y_EXTRA/(0.00000001 + abs(self.RANDOM_KID)))
            else:
                self.X_EXTRA = -1 * abs(self.Y_EXTRA/(0.00000001 + abs(self.RANDOM_KID)))

            self.FINAL_X, self.FINAL_Y = self.START_X + self.X_EXTRA, self.START_Y + self.Y_EXTRA
            
            ## HORIZONTAL
            self.Y_STEP = TILE_SIZE
            self.X_STEP = self.Y_STEP/(0.00000001 + abs(self.RANDOM_KID)) ### hahahahaa HOLY IS THAT A GEOMETRY DASH REFERENCE
            
            for i in range(20):
                try:
                    if self.map.wall_at(self.FINAL_X, self.FINAL_Y):
                        break
                except IndexError:
                    break
                
                if self.VERTICAL_DIR >= 0:
                    self.FINAL_Y -= self.Y_STEP 
                 
                else:
                    self.FINAL_Y += self.Y_STEP
                 
                
                if self.HORIZONTAL_DIR > 0:
                    self.FINAL_X += self.X_STEP
                else:
                    self.FINAL_X -= self.X_STEP


            if self.HORIZONTAL_DIR > 0: # if facing right
                self.X_EXTRA =  TILE_SIZE - self.START_X % TILE_SIZE 
            else:
                self.X_EXTRA = -(self.START_X  % TILE_SIZE) - 0.000000001

            if self.VERTICAL_DIR > 0: ## if facing up
                self.Y_EXTRA = -1 * abs(self.X_EXTRA * self.RANDOM_KID)
            else:
                self.Y_EXTRA = abs(self.X_EXTRA * self.RANDOM_KID)

            self.FINAL_X_2, self.FINAL_Y_2  = self.START_X + self.X_EXTRA, self.START_Y + self.Y_EXTRA

            ## VERTICAL
            self.X_STEP = TILE_SIZE
            self.Y_STEP = self.X_STEP * abs(self.RANDOM_KID) 

            for i in range(20):
                try:
                    if self.map.wall_at(self.FINAL_X_2, self.FINAL_Y_2):
                        break
                except IndexError:
                    break

                if self.VERTICAL_DIR >= 0:
                    self.FINAL_Y_2 -= self.Y_STEP
        
                else:
                    self.FINAL_Y_2 += self.Y_STEP
    
                
                if self.HORIZONTAL_DIR > 0:
                    self.FINAL_X_2 += self.X_STEP
                else:
                    self.FINAL_X_2 -= self.X_STEP

            ## DISTANCE
            self.DISTANCE_1 = math.dist((self.START_X, self.START_Y), (self.FINAL_X, self.FINAL_Y))
            self.DISTANCE_2 = math.dist((self.START_X, self.START_Y), (self.FINAL_X_2, self.FINAL_Y_2))

            self.DISTANCE = min(self.DISTANCE_1, self.DISTANCE_2)

            self.NORMALIZED_DISTANCE = 1/(math.cos(self.ANGLE * math.pi/180)*self.DISTANCE + 0.00001)
            ## PAINTING
            self.COLOR *= 8000/(self.DISTANCE + 0.001)

            self.COLOR = max(0, self.COLOR)
            self.COLOR = min(self.COLOR, 255)

            self.RANDOM_PALETTE = random.uniform(0.1, 0.4)

            if self.DISTANCE_1 == self.DISTANCE:
                pygame.draw.line(SCREEN, (255, 0, 255), (self.START_X, self.START_Y), (self.FINAL_X, self.FINAL_Y))
            elif self.DISTANCE_2 == self.DISTANCE:
                pygame.draw.line(SCREEN, (255, 0, 255), (self.START_X, self.START_Y), (self.FINAL_X_2, self.FINAL_Y_2))
            
            pygame.draw.line(SCREEN, (int(color*self.COLOR), int(color*self.COLOR), int(self.RANDOM_PALETTE*self.COLOR)), (self.RAY_POSITION, self.MIDPOINT + 8000 * self.NORMALIZED_DISTANCE), (self.RAY_POSITION, self.MIDPOINT - 8000 * self.NORMALIZED_DISTANCE), ((WIDTH * TILE_SIZE)//PROJECTED_RAYS + 2))
           
            self.RAY_POSITION += WIDTH * TILE_SIZE/self.RAY_COUNT
            self.ANGLE += math.radians(RES)


    def RAY_DRAWER(self):
        pygame.draw.line(SCREEN, (255, 255, 255), (self.proxy.x + self.proxy.PLAYER_LENGTH, self.proxy.y + self.proxy.PLAYER_LENGTH), (self.proxy.x + self.proxy.PLAYER_LENGTH - (100 * math.cos(self.proxy.PLAYER_DIRECTION)), self.proxy.y + self.proxy.PLAYER_LENGTH - (100 * math.sin(self.proxy.PLAYER_DIRECTION))))


pygame.init()
#WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER = 20, 10, 90, 0.01, int(90/0.01), False
WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER = Menu(WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER)
SCREEN = pygame.display.set_mode((WIDTH * TILE_SIZE, HEIGHT * TILE_SIZE))
REFRESH_RATE = pygame.time.Clock()

PLAYER_1 = Player(208, 288, 5, 5, "???")

RC = Raycaster(100, PLAYER_1)
while True:

    REFRESH_RATE.tick(30) 

    SCREEN.fill((0, 0, 0))
    pygame.draw.rect(SCREEN, (0, 0, 0), (0, HEIGHT * TILE_SIZE/2, WIDTH * TILE_SIZE, HEIGHT * TILE_SIZE/2))

    #map.D_MAP()
    #PLAYER_1.DRAW()
    PLAYER_1.PLAYER_CONTROLS()
    RC.RayRenderer(0.7)
    map.EDIT(PLAYER_1)
    #RC.RAY_DRAWER()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    pygame.display.update()
## TO ADD:
## GAME MANAGER (instead of making player 1 do all the heavy lifting)
## main game loop
##figer out how did i work with the minigame number
## good night

## planning on using 
## angle = math.atan2(dx/dy)
## distance = (y1 - y2)/math.sin(angle)
## imma weigh the benefits first
# PLANNING ON USING DDA
