from tkinter import *
import random 

# Constants
GAME_WIDTH = 600  # Increased screen width
GAME_HEIGHT = 450  # Increased screen height
SPEED = 200
SPACE_SIZE = 25  # Adjusted size for better visibility
BODY_PARTS = 3
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BACKGROUND_COLOR = "#000000"


# Snake class represents the snake and its movements
class Snake:

    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []

        # Starting the snake at the center of the screen
        x_start = GAME_WIDTH // 2
        y_start = GAME_HEIGHT // 2

        for i in range(0, BODY_PARTS):
            self.coordinates.append([x_start - i * SPACE_SIZE, y_start])

        # Create the squares representing the snake
        for x, y in self.coordinates:
            square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)


# Food class represents the food the snake eats
class Food:

    def __init__(self):
        # Ensure that the division results in an integer by casting it
        x = random.randint(0, int(GAME_WIDTH / SPACE_SIZE) - 1) * SPACE_SIZE
        y = random.randint(0, int(GAME_HEIGHT / SPACE_SIZE) - 1) * SPACE_SIZE

        self.coordinates = [x, y]

        # Create the food item
        canvas.create_oval(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")


# Function to handle the movement of the snake and game logic
def next_turn(snake, food):
    global score  # Declare score as global to modify it

    x, y = snake.coordinates[0]

    # Update snake position based on the current direction
    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    # Insert new head at the beginning of the snake
    snake.coordinates.insert(0, (x, y))

    # Create the new square for the head
    square = canvas.create_rectangle(x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    # Check if the snake eats the food
    if x == food.coordinates[0] and y == food.coordinates[1]:
        score += 1
        label.config(text="Score:{}".format(score))
        canvas.delete("food")
        food = Food()  # Create new food
    else:
        # Remove the tail of the snake
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    # Check if the snake collides with itself or the wall
    if check_collisions(snake):
        game_over()
    else:
        # Keep the game running by calling next_turn again after a delay
        window.after(SPEED, next_turn, snake, food)


# Function to change the direction of the snake
def change_direction(new_direction):
    global direction  # Declare direction as global to modify it

    # Prevent the snake from going in the opposite direction (left <-> right or up <-> down)
    if new_direction == 'left' and direction != 'right':
        direction = new_direction
    elif new_direction == 'right' and direction != 'left':
        direction = new_direction
    elif new_direction == 'up' and direction != 'down':
        direction = new_direction
    elif new_direction == 'down' and direction != 'up':
        direction = new_direction


# Function to check if the snake collides with the wall or itself
def check_collisions(snake):
    x, y = snake.coordinates[0]

    # Check if the snake hits the wall
    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True

    # Check if the snake hits its own body
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True

    return False


# Function to handle game over
def game_over():
    canvas.delete(ALL)
    canvas.create_text(canvas.winfo_width()/2, canvas.winfo_height()/2,
                       font=('consolas', 70), text="GAME OVER", fill="red", tag="gameover")


# Create the window and set up the game interface
window = Tk()
window.title("Snake game")
window.resizable(False, False)

# Global variable for the score
score = 0
direction = 'down'  # Initial direction is 'down'

# Label to display the score
label = Label(window, text="Score:{}".format(score), font=('consolas', 40))
label.pack()

# Canvas for drawing the game elements
canvas = Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT, width=GAME_WIDTH)
canvas.pack()

# Update the window size and center it on the screen
window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")

# Bind arrow keys to change the snake's direction
window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))

# Create the snake and the food objects
snake = Snake()
food = Food()

# Start the game loop
next_turn(snake, food)

# Start the Tkinter event loop
window.mainloop()
