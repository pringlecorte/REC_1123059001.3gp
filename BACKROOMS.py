## THIS IS STILL A WORK IN PROGRESS. WORKING CODE IS MY OTHER ONE BUT ITS MORE UNOPTIMZED (well duh, obv it is)
import pygame, time, math, sys, random
pygame.init()


WIDTH = 31
HEIGHT = 31
FOV = RES = MULTIPLAYER = MINIGAME_NUMBER = PROJECTED_RAYS = 0

TILE_SIZE = 64
MAP_NUM = 3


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

        self.TAG = b"RIO"
        self.MASK = int.from_bytes(self.TAG, "big")
        self.MASK = [int(b) for b in f"{self.MASK:024b}"]
        self.default_map = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],    
        ]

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
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 0],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0],
            [0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1],
            [0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1],
            [0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 1],
            [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1],
            [1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1],
            [0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0],
            [1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0],
            [0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
            [0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0],    
        ]
        

        self.maps = {
            1:self.map1,
            2:self.map2,
            3:self.map3
        }
        


    def wall_at(self,x,y):
        if y < 0 or x < 0 or y > HEIGHT * TILE_SIZE or x > WIDTH* TILE_SIZE :
            return False

        return self.maps[MAP_NUM][int(y//TILE_SIZE)][int(x//TILE_SIZE)] != 0 

    def D_MAP(self):
        self.DIMENSIONS()

        for row in range(self.ROW_COUNT):
            for col in range(self.COL_COUNT):
                if self.maps[MAP_NUM][row][col] == 0:
                    self.COLOR = (20, 20, 20)
                elif self.maps[MAP_NUM][row][col] == 1:
                    self.COLOR = (255, 255, 255)
                elif self.maps[MAP_NUM][row][col] == 2:
                    self.COLOR = (255, 20, 20)
                pygame.draw.line(SCREEN, (255, 102, 255), ((row) * TILE_SIZE, (col - 1) * TILE_SIZE), ((row) * TILE_SIZE, (col) * TILE_SIZE))

                pygame.draw.rect(SCREEN, self.COLOR, (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE))

    def DIMENSIONS(self):
        self.ROW_COUNT = len(self.maps[MAP_NUM])
        self.COL_COUNT = len(self.maps[MAP_NUM][0])  

    
    def EDIT(self, player, time):
        self.ROW_COUNT = len(self.maps[MAP_NUM])
        self.TIME = time
        
        for row in range(self.ROW_COUNT):

            self.COL_COUNT = len(self.maps[MAP_NUM][row])
            #im not an idiot i know the number is constant for ever row and col but u never know the future

            for col in range(self.COL_COUNT):
                self.NEXT_ROW = (row + 1) % self.ROW_COUNT
                self.NEXT_COL = (col + 1) % self.COL_COUNT



                
                if self.TIME % random.randint(500, 1000) == random.randint(100, 500):
                    self.CHANGE = not self.CHANGE

                if self.CHANGE:
                    if -math.cos(player.PLAYER_DIRECTION) > 0: ## facing right
                        if col < player.x//TILE_SIZE:
                            if math.sin(player.PLAYER_DIRECTION) > 0: ## facing up
                                if row > player.y//TILE_SIZE:
                                    
                                    self.maps[MAP_NUM][row][col] = (self.maps[MAP_NUM][row][col] & self.MASK[col]) ^ self.MASK[col]

                    
                            else:
                                if row < player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] =(self.maps[MAP_NUM][row][col] & self.MASK[col]) ^ self.MASK[col]
  

                    else:
                        if col > player.x//TILE_SIZE:
                            if math.sin(player.PLAYER_DIRECTION) > 0: ## facing up
                                if row > player.y//TILE_SIZE:
                                
                                    self.maps[MAP_NUM][row][col] =(self.maps[MAP_NUM][row][col] & self.MASK[col]) ^ self.MASK[col]
                           
                    
                            else:
                                if row < player.y//TILE_SIZE:
                                    self.maps[MAP_NUM][row][col] =(self.maps[MAP_NUM][row][col] & self.MASK[col]) ^ self.MASK[col]

    def SWAP(self, player, render_dist):
        self.DIMENSIONS()
        self.ROW_COUNT = len(self.maps[MAP_NUM])
        self.TIME = time
        
        self.PLAYER_X = int(player.x // TILE_SIZE)
        self.PLAYER_Y = int(player.y // TILE_SIZE)
    
        if abs(math.cos(player.PLAYER_DIRECTION)) > abs(math.sin(player.PLAYER_DIRECTION)): #if more sideways
            if -math.cos(player.PLAYER_DIRECTION) > 0: ## if facing right
                if self.COL_COUNT - self.PLAYER_X <= render_dist:   

                    for row in range(len(self.maps[MAP_NUM])):
                        player.x = player.x % TILE_SIZE
                        self.maps[MAP_NUM][row] = self.maps[MAP_NUM][row][self.PLAYER_X:] + self.maps[MAP_NUM][row][:self.PLAYER_X]
                        

            else:
                if self.PLAYER_X <= render_dist:
                    for row in range(len(self.maps[MAP_NUM])):
                        player.x = TILE_SIZE * self.COL_COUNT - player.x % TILE_SIZE
                        self.maps[MAP_NUM][row] = self.maps[MAP_NUM][row][self.PLAYER_X + 1:] + self.maps[MAP_NUM][row][:self.PLAYER_X + 1]
                        
        else:
            if math.sin(player.PLAYER_DIRECTION) > 0: ## if up
                if self.PLAYER_Y <= render_dist:  
                    player.y = TILE_SIZE * (self.ROW_COUNT - 1) + player.y % TILE_SIZE  
                    self.maps[MAP_NUM] = self.maps[MAP_NUM][self.PLAYER_Y + 1:] + self.maps[MAP_NUM][:self.PLAYER_Y + 1]
                    
                        
                        

            else:
                if self.ROW_COUNT - self.PLAYER_Y <= render_dist:
                    player.y %= TILE_SIZE
                    self.maps[MAP_NUM] = self.maps[MAP_NUM][self.PLAYER_Y:] + self.maps[MAP_NUM][:self.PLAYER_Y]
                        
                    

        ## still working on vertical haha feel free to walk horizontally for now

    def BITWISE(self, col):
        self.OPERATIONS = {
            1:"AND",
            2:"OR",
            3:"XOR",
            4:"NOT",
        }

        self.NO_CHANGES = random.randint(1,3)
        self.OPERATIONS_LIST = []
        
        for _ in self.NO_CHANGES:
            self.OPERATIONS_CHOICE = random.randint(1, 4)
            self.OPERATIONS_LIST.append(self.OPERATIONS_CHOICE)
        
        for OPERATIONS_NO in self.OPERATIONS_LIST:
            if self.OPERATIONS[OPERATIONS_NO] == "AND":
                pass

            elif self.OPERATIONS[OPERATIONS_NO] == "OR":
                pass

            elif self.OPERATIONS[OPERATIONS_NO] == "XOR":
                pass

            elif self.OPERATIONS[OPERATIONS_NO] == "NOT":
                pass
    
    def TELEPORT(self, player, render_dist):
        self.DIMENSIONS()

        if player.y <  -2 * (TILE_SIZE): 
            player.y = (self.ROW_COUNT + 1) * (TILE_SIZE)
            player.x = random.randint(0, self.COL_COUNT - 1) * (TILE_SIZE)
            
            col = int(player.x // TILE_SIZE)
            for row in range(len(self.maps[MAP_NUM])):
                self.maps[MAP_NUM][row][col - 1] = self.maps[MAP_NUM][row][col] = self.maps[MAP_NUM][row][col + 1] = 0
           

        elif player.y > (self.ROW_COUNT + 2) * (TILE_SIZE):
            player.y =  -(TILE_SIZE)
            player.x = random.randint(0, self.COL_COUNT - 1) * (TILE_SIZE)

            col = int(player.x // TILE_SIZE)
            for row in range(len(self.maps[MAP_NUM])):
                self.maps[MAP_NUM][row][col - 1] = self.maps[MAP_NUM][row][col] = self.maps[MAP_NUM][row][col + 1] = 0
           
                
        if player.x < -2 * (TILE_SIZE):
            player.x = (self.COL_COUNT + 1) * (TILE_SIZE)
            player.y = random.randint(0, self.ROW_COUNT - 1) * (TILE_SIZE)

            row = int(player.y // TILE_SIZE)
            
            self.maps[MAP_NUM][row - 1] = self.maps[MAP_NUM][row] = self.maps[MAP_NUM][row + 1] = [0] * 24

            

        elif player.x > (self.COL_COUNT + 2) * (TILE_SIZE):
            player.x = -(TILE_SIZE)
            player.y = random.randint(0, self.ROW_COUNT - 1) * (TILE_SIZE)

            row = int(player.y // TILE_SIZE)
            
            self.maps[MAP_NUM][row - 1] = self.maps[MAP_NUM][row] = self.maps[MAP_NUM][row + 1] = [0] * 24
            
           

                

        #or x < 0 or y > HEIGHT * TILE_SIZE or x > WIDTH* TILE_SIZE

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
        self.CURSOR_SWISH = math.radians(math.sqrt(abs(dx)))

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

        if self.map.wall_at(self.x, self.y):
            print("1A1-37")
            
            self.x, self.y = 700, 500

            # coming soon


    def DRAW(self):
        pygame.draw.rect(SCREEN, (0, 255, 255), (self.x, self.y, self.PLAYER_LENGTH, self.PLAYER_LENGTH))


class Raycaster:
    def __init__(self, color, player_id):
        self.proxy = player_id
        self.map = map

        self.RAY_COUNT = PROJECTED_RAYS
        self.MIDPOINT = HEIGHT * TILE_SIZE/2

        self.RENDER_DISTANCE = 8 # TILES
        self.THRESHOLD = self.RENDER_DISTANCE - 1
        self.RENDER_DISTANCE_PIX = TILE_SIZE * (self.RENDER_DISTANCE)

    def RayRenderer(self, color):
        self.ANGLE = math.radians(-FOV//2) 
        self.RAY_POSITION = 0

        # HORIZONTAL INTERSECTION

        self.START_X = self.FINAL_X = self.proxy.x + self.proxy.PLAYER_LENGTH/2
        self.START_Y = self.FINAL_Y = self.proxy.y + self.proxy.PLAYER_LENGTH/2

        self.PLAYER_ANGLE = math.degrees(self.proxy.PLAYER_DIRECTION)
        
        for ray in range(self.RAY_COUNT):
            self.HIT_WALL = False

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
            
            for i in range(self.THRESHOLD):
                try:
                    if self.map.wall_at(self.FINAL_X, self.FINAL_Y):
                        self.HIT_WALL = True
                        break
                except IndexError:
                    self.HIT_WALL = False
                    break

                if self.VERTICAL_DIR >= 0:
                    self.FINAL_Y -= self.Y_STEP
        
                else:
                    self.FINAL_Y += self.Y_STEP
                
                self.HIT_WALL = False
    
                
                if self.HORIZONTAL_DIR > 0:
                    self.FINAL_X += self.X_STEP
                else:
                    self.FINAL_X -= self.X_STEP

            if self.HIT_WALL:
                self.DISTANCE_1 = math.dist((self.START_X, self.START_Y), (self.FINAL_X, self.FINAL_Y))
            else:
                self.DISTANCE_1 = 99999999
            
            self.HIT_WALL = False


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

            for i in range(self.THRESHOLD):
                try:
                    if self.map.wall_at(self.FINAL_X_2, self.FINAL_Y_2):
                        self.HIT_WALL = True
                        break
                except IndexError:
                    self.HIT_WALL = False
                    break

                if self.VERTICAL_DIR >= 0:
                    self.FINAL_Y_2 -= self.Y_STEP
        
                else:
                    self.FINAL_Y_2 += self.Y_STEP
    
                
                if self.HORIZONTAL_DIR > 0:
                    self.FINAL_X_2 += self.X_STEP
                else:
                    self.FINAL_X_2 -= self.X_STEP
                
                self.HIT_WALL = False

            ## DISTANCE
            if self.HIT_WALL:
                self.DISTANCE_2 = math.dist((self.START_X, self.START_Y), (self.FINAL_X_2, self.FINAL_Y_2))
            else:
                self.DISTANCE_2 = 99999999


            self.DISTANCE = min(self.DISTANCE_1, self.DISTANCE_2)

            self.NORMALIZED_DISTANCE = 1/(math.cos(self.ANGLE * math.pi/180)*self.DISTANCE + 0.00001)
            ## PAINTING
            self.COLOR *= 8000/(self.DISTANCE + 0.001)

            self.COLOR = max(0, self.COLOR)
            self.COLOR = min(self.COLOR, 255)

            self.RANDOM_PALETTE = random.uniform(0.1, 0.4)

            #if self.DISTANCE_1 == self.DISTANCE:
            #    pygame.draw.line(SCREEN, (255, 0, 255), (self.START_X, self.START_Y), (self.FINAL_X, self.FINAL_Y))
            #elif self.DISTANCE_2 == self.DISTANCE:
            #    pygame.draw.line(SCREEN, (255, 0, 255), (self.START_X, self.START_Y), (self.FINAL_X_2, self.FINAL_Y_2))
        

            if (self.DISTANCE < self.RENDER_DISTANCE_PIX):
                pygame.draw.line(SCREEN, (int(color*self.COLOR), int(color*self.COLOR), int(self.RANDOM_PALETTE*self.COLOR)), (self.RAY_POSITION, self.MIDPOINT + 8000 * self.NORMALIZED_DISTANCE), (self.RAY_POSITION, self.MIDPOINT - 8000 * self.NORMALIZED_DISTANCE), ((WIDTH * TILE_SIZE)//PROJECTED_RAYS + 2))
                

            self.RAY_POSITION += WIDTH * TILE_SIZE/self.RAY_COUNT
            self.ANGLE += math.radians(RES)


    def RAY_DRAWER(self):
        pass

class Entity:
    def __init__(self):
        self.x = 208
        self.y = 270

    def draw(self, player):
        self.DISTANCE = math.dist((player.x, player.y), (self.x, self.y))

        self.DELTA_X = self.x - player.x
        self.DELTA_Y = self.y - player.y

        
        self.REL_ANGLE = (math.atan2(-self.DELTA_Y, -self.DELTA_X) - player.PLAYER_DIRECTION) #
        self.REL_ANGLE = (self.REL_ANGLE + math.pi) % (2*math.pi) - math.pi # dont ask me

        self.POS_X = ((PROJECTED_RAYS/2) + math.degrees(self.REL_ANGLE)) * ((WIDTH * TILE_SIZE)/(PROJECTED_RAYS))
        
        self.LENGTH = 800/self.DISTANCE
        pygame.draw.rect(SCREEN, (255, 255, 255), (self.POS_X - self.LENGTH/2, HEIGHT * TILE_SIZE/2 - self.LENGTH/2, self.LENGTH, self.LENGTH))



pygame.init()
LOSSY = True

if LOSSY:
    pygame.mixer.music.load("/home/prinxx/Downloads/Nicotine Downloads/rusino, Hatsune Miku - Looping the Rooms (feat. HATSUNE MIKU).opus")
else:
    pygame.mixer.music.load("/home/prinxx/Downloads/Nicotine Downloads/01. Looping the Rooms (feat. HATSUNE MIKU)_639064328289905867.flac")
#pygame.mixer.music.play()

WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER = 24, 16, 90, 1, int(90/1), False
#WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER = Menu(WIDTH, HEIGHT, FOV, RES, PROJECTED_RAYS, MULTIPLAYER)
SCREEN = pygame.display.set_mode((WIDTH * TILE_SIZE, HEIGHT * TILE_SIZE))
REFRESH_RATE = pygame.time.Clock()

PLAYER_1 = Player(700, 500, 5, 5, "???")
Me = Entity()

RC = Raycaster(100, PLAYER_1)
TIME = 0

while True:
    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    
    REFRESH_RATE.tick(20) 

    TIME += 0.5

    SCREEN.fill((0, 0, 0))
    pygame.draw.rect(SCREEN, (0, 0, 0), (0, HEIGHT * TILE_SIZE/2, WIDTH * TILE_SIZE, HEIGHT * TILE_SIZE/2))

    #map.D_MAP()
    
    PLAYER_1.PLAYER_CONTROLS()
    RC.RayRenderer(0.7)
    map.EDIT(PLAYER_1, TIME)
    #map.TELEPORT(PLAYER_1, RC.RENDER_DISTANCE)
    map.SWAP(PLAYER_1, RC.RENDER_DISTANCE)
    PLAYER_1.DRAW()

    #Me.draw(PLAYER_1)
    #RC.RAY_DRAWER()

    #if TIME % 200 == 0:
    #    time.sleep(10)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    pygame.display.update()


## still fixing map switchin
