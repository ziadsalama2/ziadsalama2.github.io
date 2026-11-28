import pygame      # Import the Pygame library
import random      # Import random for random positions and object types

pygame.init()      # Start Pygame

# SETTINGS

WIDTH = 600        # Width of the game window
HEIGHT = 700       # Height of the game window

# Create the game window
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Set the window title
pygame.display.set_caption("Catch the Star")

# Colors (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 120, 255)
RED = (255, 0, 0)

# Create the font
font = pygame.font.SysFont(None, 36)

# IMAGES

import os          # Used to find image files

# Get the folder where this Python file is saved
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load the moon image
moon = pygame.image.load(os.path.join(BASE_DIR, "moon.jpeg"))
# Resize the moon
moon = pygame.transform.scale(moon, (100, 60))

# Load the normal star
star_img = pygame.image.load(os.path.join(BASE_DIR, "star.png"))
# Resize the normal star
star_img = pygame.transform.scale(star_img, (30, 30))

# Load the golden star
gold_star = pygame.image.load(os.path.join(BASE_DIR, "gold-star.jpeg"))
# Resize the golden star
gold_star = pygame.transform.scale(gold_star, (30, 30))

# Load the heart
heart = pygame.image.load(os.path.join(BASE_DIR, "heart.png"))
# Resize the heart
heart = pygame.transform.scale(heart, (30, 30))

# Load the bomb
bomb = pygame.image.load(os.path.join(BASE_DIR, "bomb.png"))
# Resize the bomb
bomb = pygame.transform.scale(bomb, (30, 30))


# PLAYER

class Player:

    # Runs when a Player object is created
    def __init__(self):
        self.width = 100      # Player width
        self.height = 20      # Player height
        self.x = WIDTH // 2 - self.width // 2   # Start in the middle
        self.y = HEIGHT - 50                    # Near the bottom
        self.speed = 8                          # Movement speed

    # Move the player
    def move(self):

        # Check which keys are pressed
        keys = pygame.key.get_pressed()

        # Move left
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed

        # Move right
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.width:
            self.x += self.speed

    # Draw the moon on the screen
    def draw(self):
        screen.blit(moon, (self.x, self.y - 20))


# STAR

class Star:

    # Runs when a Star object is created
    def __init__(self):
        self.reset()   # Set the star's starting values

    # Reset the falling object
    def reset(self):

        # Random X position
        self.x = random.randint(20, WIDTH - 20)

        # Start above the screen
        self.y = -20

        # Collision radius
        self.radius = 12

        # Random falling speed
        self.speed = random.randint(4, 7)

        # Randomly choose the object type
        # There are more normal stars than gold stars and bombs
        self.type = random.choice(["star", "star", "star", "gold", "bomb"])

    # Move the object downward
    def move(self):

        # Move down by its speed
        self.y += self.speed

        # Slowly increase the speed to make the game harder
        if self.speed < 12:
            self.speed += 0.001

    # Draw the correct image
    def draw(self):

        # Draw a golden star
        if self.type == "gold":
            screen.blit(gold_star, (self.x - 15, self.y - 15))

        # Draw a bomb
        elif self.type == "bomb":
            screen.blit(bomb, (self.x - 15, self.y - 15))

        # Otherwise draw a normal star
        else:
            screen.blit(star_img, (self.x - 15, self.y - 15))

# SCORE

class Score:

    # Runs when a Score object is created
    def __init__(self):
        self.points = 0      # Player starts with 0 points
        self.lives =  3      # Player starts with 3 hearts

    # Draw the score and hearts
    def draw(self):

        # Create the score text
        text = font.render(f"Score: {self.points}", True, BLACK)

        # Display the score
        screen.blit(text, (15, 15))

        # Draw one heart for each life
        for i in range(self.lives):
            screen.blit(heart, (180 + i * 35, 10))


# BUTTON

class Button:

    # Runs when a Button object is created
    def __init__(self):

        # Create the Restart button rectangle
        self.rect = pygame.Rect(WIDTH // 2 - 80, HEIGHT // 2 + 50, 160, 50)

    # Draw the Restart button
    def draw(self):

        # Draw the blue rectangle
        pygame.draw.rect(screen, BLUE, self.rect)

        # Create the button text
        text = font.render("Restart", True, WHITE)

        # Center the text inside the button
        text_rect = text.get_rect(center=self.rect.center)

        # Draw the text
        screen.blit(text, text_rect)

    # Check if the button was clicked
    def clicked(self, pos):
        return self.rect.collidepoint(pos)

# GAME

class Game:

    # Runs when a Game object is created
    def __init__(self):

        # Create the player
        self.player = Player()

        # Create the falling object
        self.star = Star()

        # Create the score system
        self.score = Score()

        # Create the restart button
        self.button = Button()

        # Create a clock to control FPS
        self.clock = pygame.time.Clock()

        # Game is running
        self.running = True

        # Game is not over yet
        self.game_over = False

    # Restart the game
    def reset(self):

        # Create a new player
        self.player = Player()

        # Create a new falling object
        self.star = Star()

        # Reset score and hearts
        self.score = Score()

        # Continue the game
        self.game_over = False

    # Check if the player catches the object
    def check_collision(self):

        # Create an invisible rectangle around the player
        player_rect = pygame.Rect(self.player.x, self.player.y - 20,
                                  self.player.width, 40)

        # Create an invisible rectangle around the object
        star_rect = pygame.Rect(self.star.x - 12, self.star.y - 12,
                                24, 24)

        # Check if the rectangles touch
        if player_rect.colliderect(star_rect):

            # Gold star gives 5 points
            if self.star.type == "gold":
                self.score.points += 5

            # Bomb removes one heart
            elif self.star.type == "bomb":
                self.score.lives -= 1

            # Normal star gives 1 point
            else:
                self.score.points += 1

            # End the game if no hearts are left
            if self.score.lives <= 0:
                self.game_over = True

            # Otherwise create a new object
            else:
                self.star.reset()

    # Check if the player missed the object
    def check_missed(self):

     if self.star.y > HEIGHT:

        # Lose a heart only if a star or gold star is missed
        if self.star.type != "bomb":
            self.score.lives -= 1

            if self.score.lives <= 0:
                self.game_over = True

        # Create a new falling object
        self.star.reset()

    # Draw the Game Over screen
    def draw_game_over(self):

        # Create the Game Over text
        text = font.render("GAME OVER", True, RED)

        # Draw the text
        screen.blit(text, (WIDTH // 2 - 90, HEIGHT // 2 - 40))

        # Draw the Restart button
        self.button.draw()

    # Main game loop
    def run(self):

        # Keep the game running until the player closes it
        while self.running:

            # Check all events
            for event in pygame.event.get():

                # Close the game window
                if event.type == pygame.QUIT:
                    self.running = False

                # If the game is over
                if self.game_over:

                    # Check for a mouse click
                    if event.type == pygame.MOUSEBUTTONDOWN:

                        # Restart if the button is clicked
                        if self.button.clicked(event.pos):
                            self.reset()

            # Fill the background with white
            screen.fill(WHITE)

            # Play the game if it isn't over
            if not self.game_over:

                # Move the player
                self.player.move()

                # Move the falling object
                self.star.move()

                # Check if the player caught it
                self.check_collision()

                # Check if it was missed
                self.check_missed()

                # Draw everything
                self.player.draw()
                self.star.draw()
                self.score.draw()

            # Otherwise show the Game Over screen
            else:
                self.draw_game_over()

            # Update the display
            pygame.display.update()

            # Run at 60 frames per second
            self.clock.tick(60)

        # Close Pygame
        pygame.quit()


# START GAME

# Create the game object
game = Game()

# Start the game
game.run()