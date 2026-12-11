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


def is_outside_bounds(object):
    object_x, object_y = object[0].x, object[0].y
    if object_x < 0:
        return "left"
    elif object_x > 640:
        return "right"
    elif object_y < 0:
        return "top"
    elif object_y > 480:
        return "bottom"
    else:
        return 0


def reflect_ball(ball, other=None):
    if isinstance(other, str):
        print("bounce off wall")
    else:
        print("bounce off object")


def move_ball(ball, reverse=None):
    ball_obj = ball[0]
    ball_speed = ball[1]
    if reverse:
        ball_speed = (ball[1] + 1) * -1
    ball_coords = polar_to_cartesian(ball_speed, ball[2])

    ball_obj.x += ball_coords[0]
    ball_obj.y += ball_coords[1]
    return ball


def draw(player1, player2, balls):
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), player1)
    pygame.draw.rect(screen, (50, 150, 255),
                     player2)

    for ball in balls:
        ball[0].draw(screen, (255, 255, 255))

    pygame.display.flip()
    clock.tick(60)


def main():
    running = True
    player1_speed = 2
    player2_speed = 2

    player1 = pygame.Rect(50, 200, 8, 100)
    player2 = pygame.Rect(590, 200 - 50, 8, 100)

    ball_speed, ball_angle = 2, random.randint(
        0, 360)

    ball = Circle(320, 240, 4)  # Length|Width|Radius
    balls = [[ball, ball_speed, ball_angle]]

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

        for ball in balls:
            ball = move_ball(ball)
            ball_obj = ball[0]

            boundry = is_outside_bounds(ball)
            if boundry != 0:
                rand = random.randint(-20, 20)
                if boundry == "left" or boundry == "right":
                    balls.remove(ball)
                    continue
                else:
                    ball[2] = ball[2] * -1 + rand
                    if boundry == "top":
                        ball_obj.y = ball_obj.radius
                    else:
                        ball_obj.y = 480 - ball_obj.radius

            for player in [player1, player2]:
                ball_rect = pygame.Rect(
                    ball_obj.x - ball_obj.radius, ball_obj.y - ball_obj.radius, ball_obj.radius * 2, ball_obj.radius * 2)
                if player.colliderect(ball_rect):
                    rand = random.randint(-10, 10)
                    if ball_obj.y < player.top:
                        ball[2] = ball[2] * -1 + rand
                        ball_obj.y = player.top - ball_obj.radius
                    elif ball_obj.y > player.bottom:
                        ball[2] = ball[2] * -1 + rand
                        ball_obj.y = player.bottom + ball_obj.radius
                    else:
                        ball[2] = 180 - ball[2] + rand
                        if player.x < 320:
                            ball_obj.x = player.right + ball_obj.radius
                        else:
                            ball_obj.x = player.left - ball_obj.radius

        draw(player1, player2, balls)
    pygame.quit()


if __name__ == "__main__":
    main()
