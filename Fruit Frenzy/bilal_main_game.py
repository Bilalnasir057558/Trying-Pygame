def main():
    import pygame
    import os
    os.environ['SDL_VIDEO_WINDOW_POS'] = "0,0"
    pygame.init()

    # screen dimensions
    info = pygame.display.Info()
    screen_width = info.current_w
    screen_height = info.current_h
    game_window = pygame.display.set_mode((screen_width, screen_height))

    bg_image = pygame.image.load("Untitled design.png")
    bg_image = pygame.transform.scale(bg_image, (screen_width, screen_height))

    # basket attributes
    basket_width = 160
    basket_height = 128

    # basket initial coordinates
    basket_x = 700
    basket_y = screen_height-128

    # load image
    basket = pygame.image.load("basket.png")
    basket = pygame.transform.scale(basket, (basket_width, basket_height))

    running = True
    while running:
        game_window.blit(bg_image, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        game_window.blit(basket, (basket_x, basket_y))



        
        pygame.display.update()
main()