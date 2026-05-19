import pygame
pygame.init()
pygame.mixer.init()

WIDTH,HEIGHT = 800,600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.mixer.music.load("music.mp3")
background = pygame.image.load("leaopard skin.jpg")

background = pygame.transform.scale(background, (WIDTH, HEIGHT))

pygame.mixer.music.play(-1)
 

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, (0, 0))
    pygame.display.flip()
pygame.quit()
