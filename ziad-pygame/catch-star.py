import pygame
import random
import os

pygame.init()

# SETTINGS
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Star")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
RED = (255, 0, 0)

font = pygame.font.SysFont(None, 36)


# IMAGES
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

moon = pygame.image.load(os.path.join(BASE_DIR, "moon.jpeg"))
moon = pygame.transform.scale(moon, (100, 60))

star_img = pygame.image.load(os.path.join(BASE_DIR, "star.png"))
star_img = pygame.transform.scale(star_img, (30, 30))

gold_star = pygame.image.load(os.path.join(BASE_DIR, "gold-star.jpeg"))
gold_star = pygame.transform.scale(gold_star, (30, 30))

heart = pygame.image.load(os.path.join(BASE_DIR, "heart.png"))
heart = pygame.transform.scale(heart, (30, 30))

bomb = pygame.image.load(os.path.join(BASE_DIR, "bomb.png"))
bomb = pygame.transform.scale(bomb, (30, 30))


# PLAYER
class Player:

    def __init__(self):
        self.width = 100
        self.height = 20
        self.x = WIDTH // 2 - self.width // 2
        self.y = HEIGHT - 50
        self.speed = 8

    def move(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed

        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed

    def draw(self):
        screen.blit(moon, (self.x, self.y - 20))


# STAR
class Star:

    def __init__(self):
        self.reset()

    def reset(self):
        self.x = random.randint(20, WIDTH - 20)
        self.y = -20
        self.radius = 12
        self.speed = random.randint(4, 7)
        self.type = random.choice(["star", "star", "star", "gold", "bomb"])

    def move(self):
        self.y += self.speed

        if self.speed < 12:
            self.speed += 0.001

    def draw(self):
        if self.type == "gold":
            screen.blit(gold_star, (self.x - 15, self.y - 15))

        elif self.type == "bomb":
            screen.blit(bomb, (self.x - 15, self.y - 15))

        else:
            screen.blit(star_img, (self.x - 15, self.y - 15))


# SCORE
class Score:

    def __init__(self):
        self.points = 0
        self.lives = 3

    def draw(self):
        text = font.render(f"Score: {self.points}", True, BLACK)
        screen.blit(text, (15, 15))

        for i in range(self.lives):
            screen.blit(heart, (180 + i * 35, 10))


# BUTTON
class Button:

    def __init__(self):
        self.rect = pygame.Rect(WIDTH // 2 - 80, HEIGHT // 2 + 50, 160, 50)

    def draw(self):
        pygame.draw.rect(screen, BLUE, self.rect)

        text = font.render("Restart", True, WHITE)
        text_rect = text.get_rect(center=self.rect.center)

        screen.blit(text, text_rect)

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

# GAME
class Game:

    def __init__(self):
        self.player = Player()
        self.star = Star()
        self.score = Score()
        self.button = Button()

        self.clock = pygame.time.Clock()

        self.running = True
        self.game_over = False

    def reset(self):
        self.player = Player()
        self.star = Star()
        self.score = Score()

        self.game_over = False

    def check_collision(self):

        player_rect = pygame.Rect(
            self.player.x,
            self.player.y - 20,
            self.player.width,
            40
        )

        star_rect = pygame.Rect(
            self.star.x - 12,
            self.star.y - 12,
            24,
            24
        )

        if player_rect.colliderect(star_rect):

            if self.star.type == "gold":
                self.score.points += 5

            elif self.star.type == "bomb":
                self.score.lives -= 1

            else:
                self.score.points += 1

            if self.score.lives <= 0:
                self.game_over = True
            else:
                self.star.reset()

    def check_missed(self):

        if self.star.y > HEIGHT:

            # Lose a heart only if a star or gold star is missed
            if self.star.type != "bomb":
                self.score.lives -= 1

                if self.score.lives <= 0:
                    self.game_over = True

            # Create a new falling object
            self.star.reset()

    def draw_game_over(self):
        text = font.render("GAME OVER", True, RED)
        screen.blit(text, (WIDTH // 2 - 90, HEIGHT // 2 - 40))

        self.button.draw()

    def run(self):

        while self.running:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.running = False

                if self.game_over:

                    if event.type == pygame.MOUSEBUTTONDOWN:

                        if self.button.clicked(event.pos):
                            self.reset()

            screen.fill(WHITE)

            if not self.game_over:

                self.player.move()
                self.star.move()

                self.check_collision()
                self.check_missed()

                self.player.draw()
                self.star.draw()
                self.score.draw()

            else:
                self.draw_game_over()

            pygame.display.update()
            self.clock.tick(60)

        pygame.quit()

# START GAME
if __name__ == "__main__":
    game = Game()
    game.run()