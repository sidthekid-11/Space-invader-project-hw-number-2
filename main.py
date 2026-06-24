import pygame
import math
import random

SCREENWIDTH = 800
SCREENHEIGHT = 500
PLAYERSTARTX = 370
PLAYERSTARTY = 380
ENEMYSTARTYMIN = 50
ENEMYSTARTYMAX = 150
ENEMYSPEEDX = 3
ENEMYSPEEDY = 40
BULLETSPEEDY = 10
COLLISIONDISTANCE = 27

pygame.init()

screen = pygame.display.set_mode((SCREENWIDTH,SCREENHEIGHT))

bg = pygame.image.load('background.png')

pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

playerimg = pygame.image.load('player.png')
playerx = PLAYERSTARTX
playery = PLAYERSTARTY
playerXchange = 0

enemyimg = []
enemyx = []
enemyy = []
enemyxchange = []
enemyychange = []
numofenemy = 6

for i in range(numofenemy):
    enemyimg.append(pygame.image.load('enemy.png'))
    enemyx.append(random.randint(0, SCREENWIDTH - 64))
    enemyy.append(random.randint(ENEMYSTARTYMIN, ENEMYSTARTYMAX))
    enemyxchange.append(ENEMYSPEEDX)
    enemyychange.append(ENEMYSPEEDY)

bulletimg = pygame.image.load('bullet.png')
bulletx = 0
bullety = PLAYERSTARTY
bulletxchange = 0
bulletychange = BULLETSPEEDY
bulletstate = "ready"

scorevalue = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textx = 10
texty = 10

overfont = pygame.font.Font('freesansbold.ttf', 64)

def showscore(x,y):
    score = font.render("Score : " + str(scorevalue), True, (255, 255, 255))
    screen.blit(score, (x,y))

def gameovertext():
    overtext = overfont.render("Game Over", True, (255, 255, 255))
    screen.blit(overtext, (200, 250))

def player(x, y):
    screen.blit(playerimg, (x,y))

def enemy(x,y,i):
    screen.blit(enemyimg[i], (x,y))

def firebullet(x,y):
    global bulletstate
    bulletstate = "fire"
    screen.blit(bulletimg, (x + 16, y + 16))

def iscollision(enemyx, enemyy, bulletx, bullety):
    distance = math.sqrt((enemyx - bulletx) ** 2 + (enemyy - bullety) ** 2)
    return distance < COLLISIONDISTANCE

running = True
while running: 
    screen.fill((0,0,0))
    screen.blit(bg, (0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerXchange = -5
            if event.key == pygame.K_RIGHT:
                playerXchange = 5
            if event.key == pygame.K_SPACE and bulletstate == "ready":
                bulletx = playerx
                firebullet(bulletx, bullety)
        if event.type == pygame.KEYUP and event.key in [pygame.K_LEFT, pygame.K_RIGHT]:
            playerXchange = 0


    playerx += playerXchange
    playerx = max(0,min(playerx, SCREENWIDTH-64))
                
    for i in range(numofenemy):
        if enemyy[i] > 340:
            for j in range(numofenemy):
                enemyy[j] = 2000
            gameovertext()
            break

        enemyx[i] += enemyxchange[i]
        if enemyx[i] <= 0 or enemyx[i] >= SCREENWIDTH - 64:
            enemyxchange[i] *= -1
            enemyy[i] += enemyychange[i]

        if iscollision(enemyx[i], enemyy[i], bulletx, bullety):
            bullety = PLAYERSTARTY
            bulletstate = "ready"
            scorevalue += 1
            enemyx[i] = random.randint(0, SCREENWIDTH - 64)
            enemyy[i] = random.randint(ENEMYSTARTYMIN, ENEMYSTARTYMAX)

        enemy(enemyx[i], enemyy[i], i)

    if bullety <= 0:
        bullety = PLAYERSTARTY
        bulletstate = "ready"
    elif bulletstate == "fire":
        firebullet(bulletx, bullety)
        bullety -= bulletychange

    player(playerx, playery)
    showscore(textx, texty)
    pygame.display.update()