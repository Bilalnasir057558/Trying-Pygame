import pygame
import random
import math
from pygame import mixer

# Initializing all Pygame modules, setting up everything needed for graphics,
# sound, and events to work properly
pygame.init()

# Title and Icon
pygame.display.set_caption('Space Invaders')
# loads an image and assign it to the variable
icon = pygame.image.load("ufo.png")
# sets the loaded image(icon) as the window's icon
pygame.display.set_icon(icon)

# Create the screen (set_mode method takes a tuple (width, height))
screen = pygame.display.set_mode((800, 600))

# background
background = pygame.image.load('background.png')

# Background sound
mixer.music.load("background.wav")
mixer.music.play(-1) # -1 to loop the music when it ends

# Player
playerImg = pygame.image.load("space-invaders.png") # Load player image
playerX = 370 # initial horizontal position of player
playerY = 450 # initial vertical position of player
playerX_change = 0 # change in horizontal position

# Enemy (the position of our enemy changes at every time the program runs, it is random)
# defining empty lists to add enemies and their coordinates into them
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
no_of_enemies = 6

# loop to put images, their x and y coordinates in a list six times
for i in range(no_of_enemies):
    enemyImg.append(pygame.image.load("alien.png"))
    enemyX.append(random.randint(0, 736))
    enemyY.append(random.randint(20, 150))
    enemyX_change.append(4)
    enemyY_change.append(40)

# Bullet
# ready - You can't see the bullet on the screen
# fire -  The bullet is currently moving
bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = 450
bulletX_change = 0
bulletY_change = 5
bullet_state = 'ready' # initially bullet is at ready position, and we can't see it until we press space bar

# Score
score_value = 0
# defining the font
font = pygame.font.Font("freesansbold.ttf", 32)
# Position of text
textX = 10
textY = 10

# Game Over Text
over_font = pygame.font.Font("freesansbold.ttf", 64)

# To show score(text), we first render(converting into graphical object)
# and then blit(displays or draws on the screen at specific position)
def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (textX, textY))


def game_over():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))


# Function for drawing an image on the screen
def player(x, y):
    # Draw player at (playerX, playerY) position
    screen.blit(playerImg, (x, y)) # position must be in tuple

# Function to draw enemies on the screen
def enemy(x, y, i): # we also specify the value of i
    screen.blit(enemyImg[i], (x, y))

# Function to draw the bullet when the SPACE BAR is pressed
def fire_bullet(x, y):
    global bullet_state  # we want to access the state of bullet that's why we make it global
    bullet_state = 'fire' # the state is changed to fire when space is pressed
    screen.blit(bulletImg, (x+16, y-10))  # we added some coordinates so that
                                            # the bullet appears to move from the top of spaceship

def isCollision(enemyX, enemyY, playerX, playerY):
    # we use distance b/w bullet and enemy (distance formula)
    D = math.sqrt(((enemyX-playerX)**2) + ((enemyY-playerY)**2))
    if D <= 27:
        # collision occurs if distance is < 27
        return True
    else:
        return False


# Everything happening inside the game window is as event e.g. close button etc.
running = True
# Infinite game loop until the game is exited (every event must be written in this loop)
while running:
    # Background colour(fill method takes a tuple (Red, Green, Blue) *0-255
    screen.fill((0, 0, 0))

    # Drawing background on the screen
    # adding a bg increases the rendering load, making character movement slower
    # due to extra processing
    screen.blit(background, (0, 0)) # draw at 0,0 to cover screen from top-left corner

    # fetches all events
    for event in pygame.event.get():
        # iterates over each event to check them individually
        if event.type == pygame.QUIT:
            # Checks if the event type is pygame.QUIT, which happens when the
            # window's close button is clicked
            running = False

        # it checks whether any keystroke is pressed
        if event.type == pygame.KEYDOWN:
            # it checks if the keystroke pressed is Left or Right
            if event.key == pygame.K_LEFT:
                playerX_change = -3 # Change at X-axis decreases
            if event.key == pygame.K_RIGHT:
                playerX_change = 3 # Change at X-axis increases

            # When we press Space bar,we first check if the state of bullet
            # is ready then the current X-coordinate of the spaceship
            # is saved into the variable bulletX because we don't want
            # to change the X-coordinate when the bullet is moving (fire state)
            # and the function for drawing bullet is called.
            if event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_sound = mixer.Sound("laser.wav")
                    bullet_sound.play()
                    bulletX = playerX
                    fire_bullet(bulletX, bulletY)

        # it checks whether the keystroke is released
        if event.type == pygame.KEYUP:
            # checks if the keystroke released is Left or Right
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                playerX_change = 0 # No change at X-axis

    # increases or decreases the X-Coordinate of player according to the change
    # whenever Left or Right key is pressed
    playerX += playerX_change

    # It makes sure that our spaceship would not go beyond game window
    # if X-Coordinate becomes less than or equal to 0, it sets X-Coordinate to 0
    if playerX <= 0:
        playerX = 0
    # if X-Coordinate becomes greater than or equal to 736, it sets X-Coordinate to 736
    elif playerX >= 736: # it's not 800px because spaceship is 64px wide so we have to subtract it's px
        playerX = 736

    # Movement of enemy
    for i in range(no_of_enemies):
        # we put i in [], so that we specify the specific value in the list

        # Game Over
        # checks if a single enemy is at 400, all enemies disappear and game is over
        if enemyY[i] > 350:
            for j in range(no_of_enemies):
                enemyY[j] = 2000
            game_over()
            break


        enemyX[i] += enemyX_change[i]
        # checks if an enemy hits the boundary so it moves in the opposite direction
        if enemyX[i] <= 0: # if enemy hits left boundary, the Change is increased and then added in X-coordinate
                        # and Change at Y is added to Y-coordinate
            enemyX_change[i] = 3
            enemyY[i] += enemyY_change[i]
        elif enemyX[i] >= 736: # if enemy hits right boundary, the Change is decreased
                            # and Change at Y is added to Y-coordinate
            enemyX_change[i] = -3
            enemyY[i] += enemyY_change[i]

        # Check if Collision occurs or not (put in loop to check for every enemy)
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:# function return True if collision occurs
            explosion_sound = mixer.Sound("explosion.wav")
            explosion_sound.play()
            bulletY = 450  # bullet is reset to its initial position,
            bullet_state = 'ready'  # bullet disappears when it collides
            score_value += 1
            # after collision, every enemy respawns at random coordinates
            enemyX[i] = random.randint(0, 736)
            enemyY[i] = random.randint(20, 150)

        # function call in loop to display every enemy at every frame
        enemy(enemyX[i], enemyY[i], i)

    # function call in game loop to display spaceship at every frame
    player(playerX, playerY)

    # Movement of Bullet
    # It resets the value of Y-coordinate of bullet as soon as it goes to the top
    # and changes its state to 'ready' because then we can't see the bullet
    if bulletY <= 0:
        bulletY = 450
        bullet_state = 'ready'

    if bullet_state == 'fire':
        # when the bullet state is 'fire', it draws at every frame.
        # That's why we call the function in while loop,
        # the Y-coordinate also decreases as it draws
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletY_change

    # call show_score in while loop to show score at every frame
    show_score(textX, textY)

    # refreshes the screen with the latest changes made e.g. bg color, image etc.
    pygame.display.update()

