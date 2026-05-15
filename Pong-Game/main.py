"""
PONG-style Game
"""
import pygame
import sys
import random
black = (0, 0, 0)
white = (255, 255, 255)
width = 960
height = 540
ball_size = 30
paddle_width = 10
paddle_height = 80
margin = 20
delay = 500
ball_speed = 2
delay_text = 1500
delay_text2 = 3000
score_file = "scores.txt"
winning_score = 3
text_space = 50


def draw_text(surface, text, size, color, x, y):
    """
    Simplifies text creation
    """
    font = pygame.font.Font('freesansbold.ttf', size)
    label = font.render(text, True, color)
    rect = label.get_rect()
    rect.center = (x, y)
    surface.blit(label, rect)


def scoring_history(scr, win_rect):
    """
    Saves scores to a text file
    """
    scores = []
    try:
        # Here results are read
        with open(score_file, "r") as f:
            lines = f.readlines()
            scores = lines[-5:]
            scores.reverse()
    # Check if notepad file is not empty
    except IOError:
        scores = ["No history"]

    while True:
        scr.fill(black)
        draw_text(scr, "Scoring history (Last 5 games)", 48, "red",
                  win_rect.centerx, text_space)
        y_pos = 120
        for line in scores:
            draw_text(scr, line.strip(), 32, white, win_rect.centerx, y_pos)
            y_pos += text_space

        draw_text(scr, "Press SPACE to return", 24, "red",
                  win_rect.centerx, win_rect.bottom - text_space)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    return


def hello_screen(scr, win_rect):
    """
    Function which shows hello on the screen for 1.5 seconds
    """
    while True:
        scr.fill(black)
        draw_text(scr, "Welcome",
                  32, "red", win_rect.centerx, win_rect.centery)
        pygame.display.flip()
        pygame.time.delay(delay_text)
        break


def save_score(winner, s1, s2):
    """
    Function which saves scores in notepad file
    """
    try:
        with open(score_file, "a") as f:
            f.write(f"{winner} won | {s1}:{s2}\n")
    except IOError:
        print("Error")


def menu_screen(scr, win_rect):
    """
    Displays main menu screen
    """
    pygame.event.clear()
    while True:
        scr.fill(black)
        # Menu navigation
        draw_text(scr, "PONG", 64, "red",
                  win_rect.centerx, win_rect.centery - 2*text_space)
        draw_text(scr, "Press 1 for Single Player", 32, "red",
                  win_rect.centerx, win_rect.centery)
        draw_text(scr, "Press 2 for Two Players", 32, "red",
                  win_rect.centerx, win_rect.centery + text_space)
        draw_text(scr, "Press 3 for Scoring history", 32, "red",
                  win_rect.centerx, win_rect.centery + 2*text_space)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "single"
                if event.key == pygame.K_2:
                    return "multi"
                if event.key == pygame.K_3:
                    return "scoring_history"


def level(scr, win_rect):
    """
    Choosing difficulty level
    """
    pygame.event.clear()
    while True:
        scr.fill(black)

        draw_text(scr, "Choose difficulty level: ", 64, "red",
                  win_rect.centerx, win_rect.centery - 2*text_space)
        draw_text(scr, "Press 1 for Easy", 32, "red",
                  win_rect.centerx, win_rect.centery)
        draw_text(scr, "Press 2 for Medium", 32, "red",
                  win_rect.centerx, win_rect.centery + text_space)
        draw_text(scr, "Press 3 for Hard", 32, "red",
                  win_rect.centerx, win_rect.centery+2*text_space)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return "easy"
                if event.key == pygame.K_2:
                    return "medium"
                if event.key == pygame.K_3:
                    return "hard"


def goodbye_screen(scr, win_rect):
    """
    Displays goodbye screen
    """
    while True:
        scr.fill(black)
        draw_text(scr, "Goodbye", 64, "red",
                  win_rect.centerx, win_rect.centery - text_space)

        pygame.display.flip()
        pygame.time.delay(delay_text2)
        break


def main():
    """
    main function which include variables
    and main loop
    """
    pygame.init()
    scr = pygame.display.set_mode((width, height))
    win = scr.get_rect()
    left_paddle = pygame.Rect(
                margin,
                win.centery - (paddle_height / 2),
                paddle_width,
                paddle_height
            )
    player1 = pygame.Rect(
            width-margin,
            win.centery - (paddle_height / 2),
            paddle_width,
            paddle_height
        )
    box = pygame.Rect(0, 0, ball_size, ball_size)
    win = scr.get_rect()
    box.center = win.center

    # Here variables are created
    score1 = 0
    score2 = 0
    myfont = pygame.font.Font('freesansbold.ttf', 36)
    difficulty = "medium"
    ai_speed = 4
    step = 5
    ball_speed_x = random.uniform(1, 2)
    ball_speed_y = random.choice([-2, 2])
    vec = [ball_speed_x, ball_speed_y]

    fps = pygame.time.Clock()
    game_mode = hello_screen(scr, win)

    # Here starts menu loop in which we are deciding if we want to check
    # scoring history or choose game mode and difficulty level
    game_mode = ""
    while True:
        game_mode = menu_screen(scr, win)

        if game_mode == "scoring_history":
            scoring_history(scr, win)
        else:
            break

    if game_mode == "single":
        difficulty = level(scr, win)
        if difficulty == "easy":
            ai_speed = 2
        if difficulty == "medium":
            ai_speed = 4
        if difficulty == "hard":
            ai_speed = 6

    # Text messages for certain type of situation
    text1 = myfont.render("You won!", True, "red")
    text2 = myfont.render("You lost!", True, "red")
    text3 = myfont.render("Player 1 won!", True, "red")
    text4 = myfont.render("Player 2 won!", True, "red")

    # Main loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

        keys = pygame.key.get_pressed()

        # Controls for player1
        if keys[pygame.K_UP]:
            player1 = player1.move(0, -step)
        elif keys[pygame.K_DOWN]:
            player1 = player1.move(0, step)

        if game_mode == "multi":

            # Controls for player2
            if keys[pygame.K_w]:
                left_paddle = left_paddle.move(0, -step)
            elif keys[pygame.K_s]:
                left_paddle = left_paddle.move(0, step)


# Ball movement, ball collisions, scoring system
# centering ball and resetting ball speed
# if one of the players score a point
        box = box.move(vec)
        if box.top < win.top or box.bottom > win.bottom:
            vec[1] = -vec[1]
        if box.right > win.right:
            vec[0] = -vec[0]
            score1 += 1
            box.center = win.center
            vec = [random.uniform(2, 3), random.choice([-2, 2])]
            pygame.time.delay(delay)

        if box.left < win.left:
            vec[0] = -vec[0]
            score2 += 1
            box.center = win.center
            vec = [-random.uniform(2, 3), random.choice([-2, 2])]
            pygame.time.delay(delay)


# Collision between one of the players or ai and ball
        if box.left < left_paddle.right and \
                abs(box.centery-left_paddle.centery) < (box.h+left_paddle.h)/2:
            vec[0] = -vec[0]
            vec[0] += 1
            if vec[1] > 0:
                vec[1] += 1
            else:
                vec[1] -= 1

        if box.right > player1.left and \
                abs(box.centery-player1.centery) < (box.h+player1.h)/2:
            vec[0] = -vec[0]
            vec[0] -= 1
            if vec[1] > 0:
                vec[1] += 1
            else:
                vec[1] -= 1


# Constrains paddle movement to the screen at
# the top and bottom of the board
        if player1.top < win.top:
            player1.top = win.top
        if player1.bottom > win.bottom:
            player1.bottom = win.bottom
        if left_paddle.top < win.top:
            left_paddle.top = win.top
        if left_paddle.bottom > win.bottom:
            left_paddle.bottom = win.bottom


# Creating ai for single player mode
        if game_mode == "single":
            if left_paddle.centery < box.centery:
                left_paddle = left_paddle.move(0, ai_speed)
            if left_paddle.centery > box.centery:
                left_paddle = left_paddle.move(0, -ai_speed)


# Displaying score
        scr.fill(black)
        score = myfont.render(f"Score: {score1} - {score2}", True, "red")
        scr.blit(score, (width/2-text_space, 10))


# Final score information
        if score1 == winning_score:
            if game_mode == "single":
                scr.blit(text2, (width/2-text_space, text_space))
                winner = "ai"
                save_score(winner, score1, score2)
            if game_mode == "multi":
                scr.blit(text4, (width/2-text_space, text_space))
                winner = "player 2"
                save_score(winner, score1, score2)
            pygame.display.flip()
            box.center = win.center
            vec = [0, 0]
            pygame.time.delay(delay_text2)
            break
        if score2 == winning_score:
            if game_mode == "single":
                scr.blit(text1, (width/2-text_space, text_space))
                winner = "player 1"
                save_score(winner, score2, score1)
            if game_mode == "multi":
                scr.blit(text3, (width/2-text_space, text_space))
                winner = "player 1"
                save_score(winner, score2, score1)
            pygame.display.flip()
            box.center = win.center
            vec = [0, 0]
            pygame.time.delay(delay_text2)
            break

        pygame.draw.rect(scr, white, left_paddle)
        pygame.draw.rect(scr, white, player1)
        pygame.draw.rect(scr, white, box)
        pygame.display.flip()
        fps.tick(60)

    # Displaying final screen
    goodbye_screen(scr, win)


if __name__ == "__main__":
    main()
