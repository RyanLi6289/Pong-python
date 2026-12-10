import pygame
from circle import Circle
import math
import random


pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()


# Turning our polar coordinates into x and y coordinates
def polar_to_cartesian(rad, degree):
    theta = math.radians(degree)
    x = rad * math.cos(theta)
    y = rad * math.sin(theta)
    return ([x, y])


def move_ball(ball_x, ball_y, ball_speed, ball_angle):
    ball_coords = polar_to_cartesian(ball_speed, ball_angle)
    ball_x += ball_coords[0]
    ball_y += ball_coords[1]
    return ball_x, ball_y


def draw(player1, player2, ball):
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), player1)
    pygame.draw.rect(screen, (50, 150, 255),
                     player2)
    ball.draw(screen, (255, 255, 255))
    pygame.display.flip()
    clock.tick(60)


def main():
    running = True
    player1_speed = 2
    player2_speed = 2

    player1 = pygame.Rect(50, 200, 8, 100)
    player2 = pygame.Rect(590, 200 - 50, 8, 100)

    ball_speed, ball_angle = 1.5, random.randint(
        0, 360)
    ball = Circle(320, 240, 4)  # Length|Width|Radius

    while running:  # while the program is running
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player1.y -= player1_speed
        if keys[pygame.K_s]:
            player1.y += player1_speed

        mouse = pygame.mouse
        mouse_pos = mouse.get_pos()
        if mouse_pos[1] < player2.y + 50:
            player2.y -= player2_speed
        elif mouse_pos[1] > player2.y + 50:
            player2.y += player2_speed

        ball.x, ball.y = move_ball(ball.x, ball.y, ball_speed, ball_angle)

        draw(player1, player2, ball)

    pygame.quit()


if __name__ == "__main__":
    main()
