import pygame, sys
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Pygame Sprites")
clock = pygame.time.Clock()
player = pygame.Rect(100, 270, 60, 60)
static = pygame.Rect(580, 270, 80, 60)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit(); sys.exit()
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  player.x -= 5
    if keys[pygame.K_RIGHT]: player.x += 5
    if keys[pygame.K_UP]:    player.y -= 5
    if keys[pygame.K_DOWN]:  player.y += 5
    player.clamp_ip(screen.get_rect())
    screen.fill((40, 40, 40))
    pygame.draw.rect(screen, (72, 199, 142), player)   # green = player
    pygame.draw.rect(screen, (255, 107, 107), static)  # red = static
    pygame.display.flip()
    clock.tick(60)