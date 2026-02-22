import pygame

pygame.init()
window = pygame.display.set_mode((500, 500))

text = pygame.font.Font(None, 36).render("MY FIRST GAME SCREEN!", True, pygame.Color("Black"))
text_rect = text.get_rect(center=(500 // 2, 500 // 2 +110))

game_screen = pygame.transform.scale(
    pygame.image.load("game_screen.png").convert_alpha(), (200, 200))
screen_rect = game_screen.get_rect(center=(500 // 2, 500 // 2 - 30))

window.fill((58, 58, 58))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        window.blit(game_screen, screen_rect)
        window.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)
    
    pygame.quit()

if __name__ == '__main__':
    game_loop()