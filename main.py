import pygame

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

def draw(player1_x, player1_y, player2_x, player2_y):
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), (player1_x, player1_y, 8, 100))
    pygame.draw.rect(screen, (50, 150, 255), (player2_x, player2_y - 50, 8, 100))
    pygame.display.flip()
    clock.tick(60)
    
def main():
    running = True
    player1_x, player1_y = 50, 200
    player2_x, player2_y = 590, 200
    player1_speed = 2
    player2_speed = 2
    
    while running: # while the program is running
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            player1_y -= player1_speed
        if keys[pygame.K_s]:
            player1_y += player1_speed
            
        mouse = pygame.mouse
        mouse_pos = mouse.get_pos()
        if mouse_pos[1] < player2_y:
            player2_y -= player2_speed
        elif mouse_pos[1] > player2_y:
            player2_y += player2_speed
        
        print(mouse_pos)
        
        draw(player1_x, player1_y, player2_x, player2_y)

    pygame.quit()

if __name__ == "__main__":
    main()