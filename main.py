import pygame
import dungeon

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

def check_decision(options: dict, decision: str):
    decision = decision.strip().lower()
    for number, option in options.items():
        if decision == number or decision == option.lower():
            return option
    return None

def main_menu():
    result = ""
    while True:
        menu_options = {
            "1": "Move",
            "2": "Open Inventory", 
            "3": "Rest", 
            "4": "Check Map",
            "5": "Exit"
        }
        for number, name in menu_options.items():
            print(f"{number}. {name}")
        decision = input("Choice: ")
        result = check_decision(menu_options, decision)
        if result != None:
            break
        else:
            print("Invalid choice, try again!")
    return result

def draw(player_x, player_y):
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), (player_x, player_y, 32, 32))
    pygame.display.flip()
    clock.tick(60)
    
def main():
    running = True
    player_x, player_y = 300, 200
    player_speed = 2
    
    while running: # while the program is running
        for event in pygame.event.get():
            print(event)
            if event.type == pygame.QUIT:
                running = False
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player_y -= player_speed
        if keys[pygame.K_a]:
            player_x -= player_speed
        if keys[pygame.K_s]:
            player_y += player_speed
        if keys[pygame.K_d]:
            player_x += player_speed
        draw(player_x, player_y)

    pygame.quit()

if __name__ == "__main__":
    main()