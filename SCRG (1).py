import pygame
import random
from pygame import mixer
pygame.init()
beatsound = mixer.Sound('jump.mpeg')
mixer.music.load('background sound.mpeg')
game_dead =mixer.Sound('game over.mpeg')
pygame.mixer.music.set_volume(0.3)
mixer.music.play(-1)
WIDTH, HEIGHT = 900, 550
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar City Runner Game")
background=pygame.image.load('nature.jpeg')
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)
GREY = (200, 200, 200)
font = pygame.font.SysFont('Super Beatpop.ttf', 28)
page = "home"
player = pygame.image.load('Luffy.jpeg')
player=pygame.transform.scale(player,(40,40))
player_imag = player.get_rect()
player_imag.x = 100
player_imag.y = 380
velocity_y = 0
gravity = 1
jump = False
trees = []
pollution = []
game_score = 0
total_score = 0
pollution_hit = 0
conditions = {
    "Air Pollution": {
        "status": "bad",
        "solutions": [("Plant Trees", 140), ("Use Public Transport", 170)]
    },
    "Garbage": {
        "status": "bad",
        "solutions": [("Recycling", 200), ("Waste Management", 160)]
    },
    "Traffic": {
        "status": "bad",
        "solutions": [("Carpool", 300), ("Public Transport", 180)]
    },
    "Water Pollution": {
        "status": "bad",
        "solutions": [("Clean Rivers",140 ), ("Stop Dumping Waste", 170)]
    },
    "Noise": {
        "status": "bad",
        "solutions": [("Control Honking",320 ), ("Silent Zones", 150)]
    }
}
def draw_button(text, x, y, w, h, color):
    pygame.draw.rect(screen, color, (x, y, w, h))
    txt = font.render(text, True, BLACK)
    screen.blit(txt, (x + 5, y + 8))
    return pygame.Rect(x, y, w, h)

def spawn_object(w, h, y):
    new = pygame.Rect(900, y, w, h)
    for obj in trees + pollution:
        if new.colliderect(obj):
            return None
    return new
clock = pygame.time.Clock()
running = True

while running:
    screen.blit(background,(0,0))
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()

    if page == "home":
        title = font.render("SOLAR CITY RUNNER GAME", True, BLACK)
        screen.blit(title, (337, 150))

        start_btn = draw_button("    START", 400, 220, 120, 40, WHITE)

        if click[0] and start_btn.collidepoint(mouse):
            page = "menu"

    elif page == "menu":
        screen.blit(font.render("Total Points: " + str(total_score), True, WHITE), (10, 10))

        play_btn = draw_button("   Play Game", 720, 10, 150, 30, GREY)
        cond_btn = draw_button(" City Conditions", 350, 200, 200, 30, GREY)

        if click[0]:
            if play_btn.collidepoint(mouse):
                page = "game"
                trees.clear()
                pollution.clear()
                game_score = 0
                pollution_hit = 0

            if cond_btn.collidepoint(mouse):
                page = "condition"

    elif page == "condition":
        screen.blit(font.render("Total Points: " + str(total_score), True, WHITE), (10, 10))
        title = font.render("City Conditions & Solutions", True, WHITE)
        screen.blit(title, (280, 40))

        y = 100

        for cond in conditions:
            data = conditions[cond]
            color = GREEN if data["status"] == "good" else RED

            pygame.draw.rect(screen, color, (50, y, 270, 40))
            screen.blit(font.render(cond + " (" + data["status"] + ")", True, WHITE), (60, y+10))

            x = 370
            for sol, cost in data["solutions"]:
                btn = draw_button(f"{sol} ({cost})", x, y, 270, 40, GREY)

                if click[0]:
                    if btn.collidepoint(mouse):
                        if total_score >= cost and data["status"] == "bad":
                            total_score -= cost
                            data["status"] = "good"

                x += 220

            y += 70

        back_btn = draw_button("Back", 10, 480, 100, 40, GREY)

        if click[0] and back_btn.collidepoint(mouse):
            page = "menu"
    elif page == "game":
        pygame.draw.line(screen, BLACK, (0, 420), (WIDTH, 420), 1)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE] and not jump:
            velocity_y = -15
            jump = True
            beatsound.set_volume(1.0)
            beatsound.play()
        velocity_y += gravity
        player_imag.y += velocity_y

        if player_imag.y >= 380:
            player_imag.y = 380
            jump = False

        screen.blit(player,(player_imag.x,player_imag.y))

        pollution_rate = 40 if conditions["Air Pollution"]["status"] == "bad" else 80

        if random.randint(1, pollution_rate) == 1:
            obj = spawn_object(30, 30, 390)
            if obj:
                pollution.append(obj)

        if random.randint(1, 50) == 1:
            obj = spawn_object(30, 50, 370)
            if obj:
                trees.append(obj)

        for t in trees[:]:
            t.x -= 5
            pygame.draw.rect(screen, GREEN, t)

            if player_imag.colliderect(t):
                game_score += 10
                trees.remove(t)
        for p in pollution[:]:
            p.x -= 5
            pygame.draw.rect(screen, GREY, p)

            if player_imag.colliderect(p):
                game_score -= 5
                pollution_hit += 1
                pollution.remove(p)

        screen.blit(font.render("Game Score: " + str(game_score), True, WHITE), (10, 10))
        screen.blit(font.render("Total: " + str(total_score), True, WHITE), (10, 40))

        if pollution_hit >= 10:
            total_score += game_score   
            page = "gameover"
            game_dead.set_volume(1.0)
            game_dead.play()

    elif page == "gameover":
        screen.blit(font.render("GAME OVER", True, RED), (380, 150))
        screen.blit(font.render("Earned: " + str(game_score), True, BLACK), (380, 200))
        screen.blit(font.render("Total: " + str(total_score), True, BLACK), (380, 240))

        restart_btn = draw_button("     Restart", 350, 300, 150, 30, BLUE)
        home_btn = draw_button("     Menu", 350, 370, 150, 30, GREY)

        if click[0]:
            if restart_btn.collidepoint(mouse):
                page = "game"
                trees.clear()
                pollution.clear()
                game_score = 0
                pollution_hit = 0

            if home_btn.collidepoint(mouse):
                page = "menu"

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()
    clock.tick(60)

pygame.quit()