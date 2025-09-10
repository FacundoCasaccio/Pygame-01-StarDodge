import pygame
import time
import random
pygame.font.init() # Initialize font module

"""
BLIT - Draw image/surface on the screen
Rect - To declare it, you need (x, y, width, height)
Fonts - Initialize module, then create the font. Then it is ready to use it for render
"""

WIDTH, HEIGHT = 1000, 800

WIN = pygame.display.set_mode((WIDTH, HEIGHT)) # Always define window
pygame.display.set_caption("Space dodge") # Window name

BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH, HEIGHT))

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60

PLAYER_VELOCITY = 5

STAR_WIDTH = 10
STAR_HEIGHT = 20
STAR_VELOCITY = 5

FONT = pygame.font.SysFont("roboto", 30)

def draw(player, elapsed_time, stars):
    WIN.blit(BG, (0, 0))
    
    time_text = FONT.render(f"Time: {round(elapsed_time)}sec", 1, "white") # 1 is for antialiasing, making text look better
    
    WIN.blit(time_text, (10, 10)) # Render time on 10, 10 coordinates
    
    pygame.draw.rect(WIN, "red", player) # Drawing on window, in red, player rectangle
    
    # Drawing stars after player makes it to appear on top of it
    for star in stars:
        pygame.draw.rect(WIN, "white", star)
    
    pygame.display.update()
    
    
# Main loop
def main():
    run = True 
    
    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    
    clock = pygame.time.Clock() # This will provide us with ticks to run the game
    
    start_time = time.time()
    elapsed_time = 0
    
    star_add_increment = 2000 # Increment to spawn new stars. Used to scale difficuly
    star_count = 0 # Counting time since last spawn of stars
    
    stars = [] # List of current stars spawned
    hit = False
    
    while run:
        # Tick returns the milliseconds since last tick, so, useful to increase counter for spawning stars by assigning to it
        star_count += clock.tick(60) # FPS
        elapsed_time = time.time() - start_time
        
        if star_count > star_add_increment: # Check if it is time to spawn more stars
            for _ in range(3): # Spawning in bunches of 3
                star_x = random.randint(0, WIDTH - STAR_WIDTH) # Random int in a valid position in X of the screen
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT) # Negative Y to start off screen
            
                stars.append(star)
                
            star_add_increment = max(200, star_add_increment - 50) # Scaling difficulty with a minimum spawnrate of 200
            star_count = 0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                break
        
        keys = pygame.key.get_pressed() # Gives a list of keys user has pressed 
        if keys[pygame.K_LEFT] and player.x - PLAYER_VELOCITY >= 0:
            player.x -= PLAYER_VELOCITY
        if keys[pygame.K_RIGHT] and player.x + player.width + PLAYER_VELOCITY <= WIDTH:
            player.x += PLAYER_VELOCITY
            
        """
        Iterate over a copy of stars list, to be able to mutate the original one without affecting the loop
        Gonna modify the original list since will be removing the ones that are already off screen 
        Also removing ones that colided with player
        """
        for star in stars[:]: 
            star.y += STAR_VELOCITY
            if star.y > HEIGHT:
                stars.remove(star) # If it is off screen, remove it from the original stars list
            elif star.y + star.height >= player.y and star.colliderect(player): # Checking first Y just to make sure it is at the same level at player, then if it collided
                stars.remove(star)
                hit = True
                break
                
        if hit:
            lost_text = FONT.render("You lost!", 1, "white")
            WIN.blit(lost_text, (WIDTH / 2 - lost_text.get_width() / 2, HEIGHT / 2 - lost_text.get_height() / 2)) # Render message centered on screen
            pygame.display.update()
            pygame.time.delay(2000) # Pausing for 4 seconds before ending the game
            break
        
        draw(player, elapsed_time, stars)
            
    pygame.quit()
    
if __name__ == "__main__": # directlty running main loop
    main()