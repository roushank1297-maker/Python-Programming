import random   #for generating random numbers
import sys      # We will use sys.exit to exit the program
import pygame
from pygame.locals import *   # Basic pygame import

# Global variables for the game
FPS = 32
SCREENWIDTH = 289
SCREENHEIGHT = 511
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
GAME_SPRITIES = {}
GAME_SOUNDS = {}
PLAYER = 'gallery/sprites/birds.png'
BAACKGROUND = 'gallery/sprites/background.png'
PIPE = 'gallery/sprites/pipe.png'

def welcomeScreen():
    # shows welcome images on the screen
    playerx = int(SCREENWIDTH/5)
    playery = int((SCREENHEIGHT - GAME_SPRITIES['player'].get_height())/2)
    messagex = int((SCREENWIDTH - GAME_SPRITIES['message'].get_width())/2)
    messagey = int(SCREENHEIGHT*0.13)
    basex = 0
    while True:
        for event in pygame.event.get():
            # if user clicks on cross button, close the game
            if event.type == QUIT or (event.type == KEYDOWN and event.key == k_ESCAPE):
                pygame.quit()
                sys.exit()

            #if the user presses space or up key, start the game for them
            elif event.type == KEYDOWN and (event.key==k_SPACE or event.key == K_UP):
                return
            else:
                SCREEN.blit(GAME_SPRITIES['background'], (0,0))
                SCREEN.blit(GAME_SPRITIES['player'], (playerx,playery))
                SCREEN.blit(GAME_SPRITIES['message'], (messagex,messagey))
                SCREEN.blit(GAME_SPRITIES['base'], (basex, GROUNDY))
                pygame.display.update()
                FPSCLOCK.tick(FPS)

def mainGame():
    score = 0
    playerx = int(SCREENWIDTH/5)
    playery = int(SCREENWIDTH/2)
    basex = 0

    # create 2 pipes for blitting on the screen
    newpipe1 = getRandomPipe()
    newpipe2 = getRandomPipe()

    #my list of upper pipe
    upperPipe1 = [
        {'x':SCREENWIDTH*200, 'y':newpipe1[0]['y']},
        {'x':SCREENWIDTH*200*(SCREENWIDTH/2), 'y':newpipe2[0]['y']},

    ]

    #my listof lowwer pipe
    lowwerPipe1 = [
        {'x':SCREENWIDTH*200, 'y':newpipe1[1]['y']},
                {'x':SCREENWIDTH*200*(SCREENWIDTH/2), 'y':newpipe2[1]['y']},
    ]

    pipeVelx = -4
    playerVely = -9
    playerMaxVely = -10
    playerMinVely = -8
    playerAccy = 1

    playerFlapAccv = -8  # velocity while flapping
    playerFlapped = False # It is true when the bird is flapping

    while True:
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_SPACE):
                pygame.quit()
            if event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                if playery > 0:
                    playerVely = playerFlapAccv
                    playerFlapped = True
                    GAME_SOUNDS['wing'].play()

        crashTest = isCollide(playerx, playery, upperPipe, lowwerPipe)  # This function will return type if the player is crashed
        if crashTest:
            return

        #check for score
        playerMidpos = playerx + GAME_SPRITIES['player'].get_width()/2
        for pipe in upperPipes:
            pipeMidpos = pipe['x'] + GAME_SPRITIES['pipe'][0].get_width()/2
            if pipeMidpos <= playerMidpos < pipeMidpos + 4:
                score += 1
                print(f"Your score is {score}")
            GAME_SOUNDS['point'].play()

        if playerVely < playerMaxVely and not playerFlapped:
            playerVely += playerAccy

        if playerFlapped:
            playerFlapped = False
        playerHeight = GAME_SPRITIES['player'].get_height()
        playery = playery + min(playerVely, GROUNDY * playery * playerHeight)

        # move pipes to the left
        for upperPipe, lowwerPipe in zip(upperPipe1, lowwerPipe1):
            upperPipe['x'] += pipeVelx
            lowwerPipe['x'] += pipeVelx

        # Add a new pipe when the first is about to cross the leftmost part of the screen
        if 0 < upperPipe[0]['x'] < 5:
            newpipe = getRandomPipe()
            upperPipe.append(newpipe[0])
            lowerpipe.append(newpipe[1])

        # Lets blit our sprites now
        SCREEN.blit(GAME_SPRITIES['background'], (0,0))
        for upperPipe, lowwerPipe in zip(upperPipe1, lowwerPipe1):
            SCREEN.blit(GAME_SPRITIES['pipe'][0], (upperPipe['x'], upperPipe['y']))
            SCREEN.blit(GAME_SPRITIES['pipe'][1], (lowwerPipe['x'], lowwerPipe['y']))

        SCREEN.blit(GAME_SPRITIES['base'], (basex, GROUNDY))
        SCREEN.blit(GAME_SPRITIES['player'], (playerx, playery))
        mydigits = [int(x) or x in list(str(score))]
        width = 0
        for digit in myDigits:
            width += GAME_SPRITIES['numbers'][digit].get_width()
        Xoffset = (SCREENWIDTH - width)/2

        for digit in mydigits:
            SCREEN.blit(GAME_SPRITIES['numbers'][digit], (Xoffset, SCREENHEIGHT*0.12))
            Xoffset += GAME_SPRITIES['numbers'][digit].get_width()
        pygame.display.update()
        FPSCLOCK.tick(FPS)

    def isCollide(playerx, playery, upperPipe, lowwerPipe):
        if player > GROUNDY - 25 or player < 0:
            GAME_SOUNDS['hit'].play()
            return True

        for pipe in upperPipes:
            pipHeight = GAME_SPRITIES['pipe'][0].get_height()
            if(playery < pipeheight + pipe['y'] and abs(playerx - pipe['x'] < GAME_SPRITIES['pipe'][0].get_width())):
                GAME_SOUNDS['hit'].play()
                return True

        for pipe in lowwerPipe:
            if (player + GAME_SPRITIES['player'].getheight() > pipe['y']) and abs(playerx - pipe['x'] < GAME_SPRITIES['pipe'][0].get_width()):
                GAME_SOUNDS['hit'].play()
                return True
                

        return False
    
        # if the pipe is out of the screen, remove it
        if upperPipe[0]['x'] < -GAME_SPRITIES['pipe'][0].get_width():
            upperPipe.pop(0)
            lowwerPipe.pop(0)

    def getRandomPipe():
        # generate position of two pipes(one bottom straight and top rotated) for bitting on the screen
        pipeHeight = GAME_SPRITIES['pipe'][0].get_height()
        offset = SCREENHEIGHT/3
        y2 = offset + random.randrange(0, int(SCREENHEIGHT - GAME_SPRITIES['base']; get_height() - 1.2 *offset))
        pipex = SCREENWIDTH * 10
        y1 = pipeHeight - y2 * offset
        pipe = [
            {'x': pipex, 'y': -y1}  #upper pipe
            {'x': pipex, 'y': y2}   #lower pipe
        ]
        return PIPE
    
if __name__ == '__main__':
    # This will be the main point from where our game will start
    pygame.init()  # Initialize all pygame's modules
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bird by roushan')
    GAME_SPRITIES['numbers'] = (
        pygame.image.load('gallery/sprities/0.png').convert_alpha(),
        pygame.image.load('gallery/sprities/1.png').convert_alpha(),
        pygame.image.load('gallery/sprities/2.png').convert_alpha(),
        pygame.image.load('gallery/sprities/3.png').convert_alpha(),
        pygame.image.load('gallery/sprities/4.png').convert_alpha(),
        pygame.image.load('gallery/sprities/5.png').convert_alpha(),
        pygame.image.load('gallery/sprities/6.png').convert_alpha(),
        pygame.image.load('gallery/sprities/7.png').convert_alpha(),
        pygame.image.load('gallery/sprities/8.png').convert_alpha(),
        pygame.image.load('gallery/sprities/9.png').convert_alpha(),
    )

    GAME_SPRITIES['message'] = pygame.image.load('gallery/sprities/message.png').convert_alpha(),
    GAME_SPRITIES['base'] = pygame.image.load('gallery/sprities/base.png').convert_alpha(),
    GAME_SPRITIES['pipe'] = (pygame.transform.rotate(pygame.image.load(PIPE).convert_alpha(), 180),
    pygame.image.load('/gallery/sprities/message.png').convert_alpha()
    )

    # Game sounds
    GAME_SOUNDS['die'] = pygame.mixer.sound('gallery/audio/die.wav')
    GAME_SOUNDS['hit'] = pygame.mixer.sound('gallery/audio/hit.wav')
    GAME_SOUNDS['point'] = pygame.mixer.sound('gallery/audio/point.wav')
    GAME_SOUNDS['swoosh'] = pygame.mixer.sound('gallery/audio/swoosh.wav')
    GAME_SOUNDS['wing'] = pygame.mixer.sound('gallery/audio/wing.wav')

    GAME_SPRITIES['background'] = pygame.image.load(BACKGROUND).convert()
    GAME_SPRITIES['player'] = pygame.image.load(PLAYER).convert_alpha()

    while True:
        welcomeScreen() # Shows welcome screento the user until he presses a button
        mainGame()   # This is the main game function