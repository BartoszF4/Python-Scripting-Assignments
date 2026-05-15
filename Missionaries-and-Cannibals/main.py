import sys
import pygame

# Constans values
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FONT_SIZE = 36
ACTOR_SIZE_X = 60
ACTOR_SIZE_Y = 100
BOAT_SIZE_X = 180
BOAT_SIZE_Y = 80
SPACE_BETWEEN_ACTORS = 60
SPACE_BETWEEN_LINES = 25
MISSIONARY_HEIGHT = 150
CANNIBALS_HEIGHT = 280
BOAT_START_X = 170
BOAT_START_Y = 420
BOAT_DISTANCE = 320
ACTOR_START_X = 20
BUTTON_WIDTH = 100
BUTTON_HEIGHT = 50

# Gamegraph first number is number of missionaries
# Second is number of canibals
# Third one is boat position (left side = 1 and right side = 0)
GAME_GRAPH = {
    # Boat on the left side
    '331': {'1c': '320', '2c': '310', '1m': '230', '2m': '130', '1m1c': '220'},
    '321': {'1c': '310', '2c': '300', '1m': '220', '2m': '120', '1m1c': '210'},
    '311': {'1c': '300', '1m': '210', '2m': '110', '1m1c': '200'},
    '301': {'1m': '200', '2m': '100'},
    '221': {'1c': '210', '2c': '200', '1m': '120', '2m': '020', '1m1c': '110'},
    '211': {'1c': '200', '1m': '110', '2m': '010', '1m1c': '100'},
    '111': {'1c': '100', '1m': '010', '2m': '-110', '1m1c': '000'},
    '021': {'1c': '010', '2c': '000'},
    '011': {'1c': '000'},
    '231': {'1c': '220', '2c': '210', '1m': '130', '2m': '030', '1m1c': '120'},
    '131': {'1c': '120', '2c': '110', '1m': '030', '1m1c': '020'},
    '031': {'1c': '020', '2c': '010'},

    # Boat on the right side
    '320': {'1c': '331'},
    '310': {'1c': '321', '2c': '331'},
    '300': {'1c': '311', '2c': '321'},
    '220': {'1c': '231', '1m': '321', '1m1c': '331'},
    '200': {'1c': '211', '2c': '221', '1m': '301', '2m': '401', '1m1c': '311'},
    '110': {'1c': '121', '2c': '131', '1m': '211', '2m': '311', '1m1c': '221'},
    '020': {'1c': '031', '1m': '121', '2m': '221', '1m1c': '131'},
    '010': {'1c': '021', '2c': '031', '1m': '111', '2m': '211', '1m1c': '121'},
    # Win situation
    '000': {}
}


# Classes
class Button:
    """
    This class is to manage
    GO button functionality
    """
    def __init__(self, text, x, y, w, h, color):
        """
        All variables needed to
        create button
        """
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.font = pygame.font.Font('freesansbold.ttf', FONT_SIZE)

    def draw(self, surface):
        """
        Function to simplify
        drawing button
        """
        pygame.draw.rect(surface, self.color, self.rect)
        pygame.draw.rect(surface, "black", self.rect, 2)
        text_surf = self.font.render(self.text, True, "black")
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def is_clicked(self, pos):
        """
        Check if button is clicked
        """
        return self.rect.collidepoint(pos)


class Actor:
    """
    Class which manages all missionaries
    cannibals and boat
    """
    def __init__(self, filename, x, y, type_name):
        """
        Getting all variables
        """
        self.type_name = type_name
        self.start_pos = (x, y)
        self.seat_index = None

        raw = pygame.image.load(filename)
        if type_name == "boat":
            self.surf = pygame.transform.scale(raw, (BOAT_SIZE_X, BOAT_SIZE_Y))
        else:
            self.surf = pygame.transform.scale(raw, (ACTOR_SIZE_X, ACTOR_SIZE_Y))

        self.rect = self.surf.get_rect(topleft=(x, y))

    def draw(self, surface):
        """
        Draw actors
        """
        surface.blit(self.surf, self.rect)


def draw_menu(window):
    """
    Function which creates
    screen with game goals, rules
    and controls
    """
    window.fill("green")
    font_title = pygame.font.Font('freesansbold.ttf', FONT_SIZE*2-20)
    font_text = pygame.font.Font('freesansbold.ttf', FONT_SIZE-10)

    title = font_title.render("Missionaries and Cannibals", True, "black")
    rules = [
        "Game rules:",
        "Three missionaries and three cannibals are on",
        "one side of a river that they wish to cross.",
        "A boat is available that can hold at most two",
        "people and at least one.",
        "You must never leave a group of missionaries",
        "outnumbered by cannibals on the same bank.",
        "Goal: find an action sequence that brings",
        "everyone safely to the opposite bank.",
        " ",
        "Controls:",
        "Mouse - choose passangers",
        "GO button - make a move",
        " ",
        "Click SPACE to start a game"
    ]
    window.blit(title, (SCREEN_WIDTH//2 - title.get_width()//2, 80))
    TITLE_HEIGHT = 180
    for line in rules:
        text = font_text.render(line, True, "black")
        window.blit(text, (SCREEN_WIDTH//2 - text.get_width()//2, TITLE_HEIGHT))
        TITLE_HEIGHT += SPACE_BETWEEN_LINES


def draw_end_screen(window, message, color):
    """
    Function with end screen
    it might be win or lose
    """
    font = pygame.font.Font('freesansbold.ttf', FONT_SIZE*2)
    msg = font.render(message, True, color)
    rect = msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
    window.blit(msg, rect)
    font_small = pygame.font.Font('freesansbold.ttf', FONT_SIZE)
    msg2 = font_small.render("SPACE - Restart", True, "black")
    rect2 = msg2.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20))
    window.blit(msg2, rect2)


def is_failure(state_str):
    """
    Check if actual state is failure
    so win or lose screen might appear
    """
    m = int(state_str[0])
    c = int(state_str[1])
    # Left bank
    if m > 0 and c > m:
        return True
    # Right bank
    m_right = 3 - m
    c_right = 3 - c
    if m_right > 0 and c_right > m_right:
        return True
    else:
        return False


def check_move_logic(current_logic_state, moving_actors):
    """
    Checks graph logic and returns new state or none.
    """
    # Creating gamegraph state
    m_count = len([a for a in moving_actors if a.type_name == "missionary"])
    c_count = len([a for a in moving_actors if a.type_name == "cannibal"])
    move_key = ""
    if m_count > 0:
        move_key += f"{m_count}m"
    if c_count > 0:
        move_key += f"{c_count}c"

    # Checking logic of next move
    if current_logic_state in GAME_GRAPH and move_key in GAME_GRAPH[current_logic_state]:
        new_state_candidate = GAME_GRAPH[current_logic_state][move_key]

        # Checking correctness of amount of missionaries and cannibals
        nm = int(new_state_candidate[0])
        nc = int(new_state_candidate[1])

        if 0 <= nm <= 3 and 0 <= nc <= 3:
            return new_state_candidate
    return None


def actor_click(actors, pos, boat_seats, boat_side, boat_rect):
    """
    Handles logic when user clicks on an actor.
    Manages entering and leaving boat logic.
    """
    for actor in actors:
        if actor.rect.collidepoint(pos):
            is_actor_left = actor.rect.centerx < SCREEN_WIDTH/2
            boat_is_left = (boat_side == 1)

            # Leaving the boat
            if actor.seat_index is not None:
                boat_seats[actor.seat_index] = None
                actor.seat_index = None
                if boat_side == 0:
                    actor.rect.topleft = (actor.start_pos[0] + 0.75*SCREEN_WIDTH, actor.start_pos[1])
                else:
                    actor.rect.topleft = actor.start_pos

            # Entering the boat
            elif (boat_is_left == is_actor_left):
                if None in boat_seats:
                    empty_slot = boat_seats.index(None)
                    boat_seats[empty_slot] = actor
                    actor.seat_index = empty_slot
                    offset_x = 30 + (empty_slot * 60)
                    actor.rect.x = boat_rect.x + offset_x
                    actor.rect.y = boat_rect.y - 50


def draw_window(window, game_state, bg_surf, boat, actors, go_button):
    """
    Function to simplify drawing windows
    """
    if game_state == "MENU":
        draw_menu(window)
    else:
        window.blit(bg_surf, (0, 0))
        boat.draw(window)
        for actor in actors:
            actor.draw(window)

        if game_state == "PLAYING":
            go_button.draw(window)

        if game_state == "FAILURE":
            draw_end_screen(window, "Failure!", "red")
        elif game_state == "SUCCESS":
            draw_end_screen(window, "Success!", "blue")

    pygame.display.flip()


def main():
    """
    Main function with main loop
    """
    pygame.init()
    window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Missionaries and Cannibals")
    clock = pygame.time.Clock()

    # Background
    bg_surf = pygame.image.load("background.png")
    bg_surf = pygame.transform.scale(bg_surf, (SCREEN_WIDTH, SCREEN_HEIGHT))
    # Appending actors
    actors = []
    for i in range(3):
        actors.append(Actor("missionary.png", ACTOR_START_X + i*SPACE_BETWEEN_ACTORS, MISSIONARY_HEIGHT, "missionary"))
        actors.append(Actor("cannibal.png", ACTOR_START_X + i*SPACE_BETWEEN_ACTORS, CANNIBALS_HEIGHT, "cannibal"))

    # Creating boat
    boat = Actor("boat.png", BOAT_START_X, BOAT_START_Y, "boat")
    go_button = Button("GO!", SCREEN_WIDTH//2 - 50, SCREEN_HEIGHT-80, BUTTON_WIDTH, BUTTON_HEIGHT, "yellow")
    boat_side = 1
    game_state = "MENU"
    animation_step = 0
    passengers = []
    boat_seats = [None, None]
    current_logic_state = "331"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            # Road from menu to game
            if game_state == "MENU":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    game_state = "PLAYING"
                continue

            # Giving possibility to restart with space
            if (game_state == "FAILURE" or game_state == "SUCCESS") and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    main()
                    return

            # Taking input from user mouse
            if game_state == "PLAYING" and event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()

                # Go button logic
                if go_button.is_clicked(pos):
                    moving_actors = [seat for seat in boat_seats if seat is not None]

                    if 1 <= len(moving_actors) <= 2:
                        new_state = check_move_logic(current_logic_state, moving_actors)

                        if new_state:
                            current_logic_state = new_state
                            game_state = "ANIMATING"
                            passengers = moving_actors
                            animation_step = 0

                # Logic associated with actors entering and leaving boat
                else:
                    actor_click(actors, pos, boat_seats, boat_side, boat.rect)

        if game_state == "ANIMATING":
            if boat_side == 1:
                direction_multiplier = 1
            else:
                direction_multiplier = -1
            speed = 5
            move_step = speed * direction_multiplier
            boat.rect.x += move_step
            for p in passengers:
                p.rect.x += move_step

            animation_step += speed

            if animation_step >= BOAT_DISTANCE:
                game_state = "PLAYING"
                if boat_side == 1:
                    boat_side = 0
                else:
                    boat_side = 1

                boat.surf = pygame.transform.flip(boat.surf, True, False)
                for p in passengers:
                    p.surf = pygame.transform.flip(p.surf, True, False)
                    p.seat_index = None

                    if boat_side == 0:
                        p.rect.topleft = (p.start_pos[0] + 0.75*SCREEN_WIDTH, p.start_pos[1])
                    else:
                        p.rect.topleft = p.start_pos

                boat_seats = [None, None]

                if current_logic_state == "000":
                    game_state = "SUCCESS"
                elif is_failure(current_logic_state):
                    game_state = "FAILURE"

        # Drawing extracted to function
        draw_window(window, game_state, bg_surf, boat, actors, go_button)
        clock.tick(60)


if __name__ == "__main__":
    main()
