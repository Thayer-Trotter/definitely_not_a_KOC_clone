from player import Player
from store import Store
import pygame
import pygame.freetype

def main():
    #setup pygame screen
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    clock = pygame.time.Clock()
    running = True
    pygame.time.set_timer(42, 5000)
    income_tick = pygame.event.Event(42)
    pygame.mouse.set_cursor(*pygame.cursors.arrow)
    pygame.mouse.set_visible(True)
    pygame.key.start_text_input()
    my_player = Player("Zembia")
    

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
            if event.type == 42:
                my_player._turn_income()
                print(my_player.current_gold)

        screen.fill("black")

        pygame.display.flip()
        clock.tick(60)


    my_player._save_character(my_player.name)
    pygame.quit()

if __name__ == "__main__":
    main()
