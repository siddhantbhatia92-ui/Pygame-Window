import pygame
pygame.init()
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("First Pygame")
image = pygame.image.load("download.jpg")
image = pygame.transform.scale(image, (100, 100))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        screen.blit(image, (123, 234))
    pygame.display.flip()
pygame.quit()
