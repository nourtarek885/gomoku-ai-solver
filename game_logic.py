import tkinter as tk
from PIL import Image, ImageTk
import math

player_black = 'b'
player_white = 'w'
input_mode = "keyboard"
lines = 19
padding = 40
canvas_size = 600
grid_size = canvas_size - 2 * padding
cell_size = 30

window = tk.Tk()
window.geometry("600x600")

wooden_image = Image.open("wooden.jpeg")
wooden_photo = ImageTk.PhotoImage(wooden_image)

canvas = tk.Canvas(window, width=600, height=600)
canvas.pack()
canvas.create_image(0, 0, anchor=tk.NW, image=wooden_photo)

for i in range(lines):
    x = (i * cell_size) + padding
    canvas.create_line(x, padding, x, canvas_size - padding, fill="black")

for i in range(lines):
    y = (i * cell_size) + padding
    canvas.create_line(padding, y, canvas_size - padding, y, fill="black")

clicked_position = None


def on_canvas_click(event):
    global clicked_position
    x = round((event.x - padding) / cell_size)
    y = round((event.y - padding) / cell_size)
    if 0 <= x < lines and 0 <= y < lines:
        clicked_position = (x, y)


def wait_for_click():
    global clicked_position
    clicked_position = None
    while clicked_position is None:
        window.update()
    return clicked_position


def draw_gui_move(x, y, player):
    color = "black" if player == 'b' else "white"
    canvas.create_oval(
        x * cell_size + padding - 15,
        y * cell_size + padding - 15,
        x * cell_size + padding + 15,
        y * cell_size + padding + 15,
        outline=color, fill=color
    )
    window.update()


canvas.bind("<Button-1>", on_canvas_click)


def initialize_board_gui():
    """Let user set up the initial board state using GUI"""
    rows, cols = (19, 19)
    board = [['_'] * cols for _ in range(rows)]

    # Instructions
    instruction_text = canvas.create_text(canvas_size // 2, padding // 2,
                                          text="Click to place BLACK stones, right-click for WHITE stones. Press Enter when done.",
                                          fill="black", font=("Helvetica", 12))

    # Bind right-click for white stones
    def on_right_click(event):
        x = round((event.x - padding) / cell_size)
        y = round((event.y - padding) / cell_size)
        if 0 <= x < lines and 0 <= y < lines and board[x][y] == '_':
            board[x][y] = player_white
            draw_gui_move(x, y, player_white)

    # Bind left-click for black stones
    def on_left_click(event):
        x = round((event.x - padding) / cell_size)
        y = round((event.y - padding) / cell_size)
        if 0 <= x < lines and 0 <= y < lines and board[x][y] == '_':
            board[x][y] = player_black
            draw_gui_move(x, y, player_black)

    # Bind Enter key to finish setup
    setup_done = False

    def finish_setup(event):
        nonlocal setup_done
        setup_done = True

    # Bind events
    canvas.bind("<Button-1>", on_left_click)
    canvas.bind("<Button-3>", on_right_click)
    window.bind("<Return>", finish_setup)

    # Wait for setup to complete
    while not setup_done:
        window.update()

    # Unbind events
    canvas.bind("<Button-1>", on_canvas_click)  # Restore normal click behavior
    canvas.unbind("<Button-3>")
    window.unbind("<Return>")

    # Remove instruction text
    canvas.delete(instruction_text)

    return board


def initialize_board_keyboard():
    """Let user set up the initial board state using keyboard input"""
    rows, cols = (19, 19)
    board = [['_'] * cols for _ in range(rows)]

    print("Enter initial board state positions (format: 'x y color', where color is 'b' for black or 'w' for white)")
    print("Example: '5 5 b' to place a black stone at position (5, 5)")
    print("Enter 'done' when finished")

    while True:
        user_input = input("Enter position or 'done': ")
        if user_input.lower() == 'done':
            break

        try:
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Please use 'x y color' format.")
                continue

            x, y, color = int(parts[0]), int(parts[1]), parts[2].lower()

            if not (0 <= x < 19 and 0 <= y < 19):
                print("Position out of range. x and y must be between 0 and 18.")
                continue

            if color not in ['b', 'w']:
                print("Invalid color. Use 'b' for black or 'w' for white.")
                continue

            if board[x][y] != '_':
                print("Position already occupied.")
                continue

            board[x][y] = color
            draw_gui_move(x, y, color)

        except ValueError:
            print("Invalid input. Please use numeric values for x and y.")

    return board


def main1():
    # Ask if the user wants to start with an initial board state
    use_initial_state = input("Do you want to set up an initial board state? (yes/no): ").lower()

    if use_initial_state == 'yes':
        setup_method = input("Choose setup method (keyboard/gui): ").lower()
        if setup_method == 'gui':
            board = initialize_board_gui()
        else:
            board = initialize_board_keyboard()
    else:
        rows, cols = (19, 19)
        board = [['_'] * cols for _ in range(rows)]

    play_human_vs_ai(board)


def main2():
    # Ask if the user wants to start with an initial board state
    use_initial_state = input("Do you want to set up an initial board state? (yes/no): ").lower()

    if use_initial_state == 'yes':
        setup_method = input("Choose setup method (keyboard/gui): ").lower()
        if setup_method == 'gui':
            board = initialize_board_gui()
        else:
            board = initialize_board_keyboard()
    else:
        rows, cols = (19, 19)
        board = [['_'] * cols for _ in range(rows)]

    play_ai_vs_ai(board)


def play_human_vs_ai(board):
    human_color = input("Do you want to be black or white? ")
    if human_color == "black":
        human_color = player_black
        computer_color = player_white
    else:
        human_color = player_white
        computer_color = player_black

    play(board, human_color, computer_color)


def play(board, human_color, computer_color):
    curr = human_color
    last_move_x = 0
    last_move_y = 0
    count = 0
    global input_mode
    input_mode = input("Choose input mode (keyboard/gui): ")

    # Find last move coordinates for computer decision making
    for i in range(lines):
        for j in range(lines):
            if board[i][j] != '_':
                last_move_x, last_move_y = i, j
                count += 1

    while not is_terminal(board):
        draw(board)
        if curr == human_color:
            while True:
                if input_mode == "keyboard":
                    try:
                        print("Enter position in x & y (0 - 18): ")
                        x = int(input("Enter x: "))
                        y = int(input("Enter y: "))
                        if is_valid_move(board, x, y):
                            make_move(board, x, y, curr)
                            draw_gui_move(x, y, human_color)
                            last_move_x = x
                            last_move_y = y
                            break
                        else:
                            print("Invalid move. Try again.")
                    except:
                        print("Invalid input. please enter numeric values.")
                else:
                    x, y = wait_for_click()
                    if is_valid_move(board, x, y):
                        make_move(board, x, y, curr)
                        draw_gui_move(x, y, human_color)
                        last_move_x = x
                        last_move_y = y
                        break
                    else:
                        print("Invalid move. Try again.")
            curr = computer_color
            count += 1
        else:
            print("Computer is thinking...")
            comp_x, comp_y = computer_turn(board, computer_color, human_color, last_move_x, last_move_y, count)
            draw_gui_move(comp_x, comp_y, computer_color)
            last_move_x, last_move_y = comp_x, comp_y
            curr = human_color
            count += 1

    draw(board)
    winner = get_winner(board)
    if winner != '_':
        if winner == 'b':
            print("Black wins!")
            canvas.create_text(canvas_size // 2, padding // 2, text="Black wins!", fill="black",
                               font=("Helvetica", 16, "bold"))
            window.update()
        else:
            print("White wins!")
            canvas.create_text(canvas_size // 2, padding // 2, text="White wins!", fill="black",
                               font=("Helvetica", 16, "bold"))
            window.update()
    else:
        print("It's a draw!")
        canvas.create_text(canvas_size // 2, padding // 2, text="It's a draw", fill="red",
                           font=("Helvetica", 16, "bold"))
        window.update()


def is_terminal(board):
    if get_winner(board) != '_':
        return True
    for row in board:
        if '_' in row:
            return False
    return True


def get_winner(board):
    return get_xth_degree(board, 5)


def draw(board):
    for row in board:
        for cell in row:
            print(cell, end=" ")
        print()


def get_available_moves(board, last_move_x, last_move_y, grid_size):
    moves = []
    movement_start_x = max(0, last_move_x - int(grid_size / 2))
    movement_start_y = max(0, last_move_y - int(grid_size / 2))
    movement_end_x = min(19, last_move_x + int(grid_size / 2))
    movement_end_y = min(19, last_move_y + int(grid_size / 2))

    for i in range(movement_start_x, movement_end_x):
        for j in range(movement_start_y, movement_end_y):
            if board[i][j] == '_':
                moves.append((i, j))

    for i in range(movement_end_x, len(board)):
        if len(moves) > 0:
            break
        for j in range(movement_end_y, len(board[i])):
            if board[i][j] == '_':
                moves.append((i, j))
                break
    moves.sort(key=lambda move: abs(move[0] - lines // 2) + abs(move[1] - lines // 2))
    return moves


def make_move(board, x, y, player):
    board[x][y] = player


def is_valid_move(board, x, y):
    return 0 <= x < 19 and 0 <= y < 19 and board[x][y] == '_'


def get_grid_size(count):
    return math.ceil(math.sqrt(count)) + 1


def get_depth(grid_size):
    if grid_size < 3:
        return 7
    elif grid_size < 5:
        return 4
    elif grid_size < 7:
        return 3
    return 2


def computer_turn(board, comp, human_color, last_move_x, last_move_y, count):
    moves = get_available_moves(board, last_move_x, last_move_y, get_grid_size(count))
    best_move, _ = minimax(board, moves, get_depth(get_grid_size(count)), True, comp, comp, human_color, last_move_x,
                           last_move_y, count)
    if best_move:
        x, y = best_move
        make_move(board, x, y, comp)
        return best_move
    return None


def minimax(board, moves, depth, maximizing_player, player, comp, human_color, last_move_x, last_move_y, count):
    if depth == 0 or is_terminal(board):
        return None, evaluate(board, comp, human_color)

    best_move = None
    if maximizing_player:
        max_eval = float('-inf')
        for move in moves:
            x, y = move
            board_copy = [row[:] for row in board]
            make_move(board_copy, x, y, player)
            _, eval_score = minimax(board_copy,
                                    get_available_moves(board_copy, last_move_x, last_move_y, get_grid_size(count)),
                                    depth - 1, False, human_color, comp, human_color, last_move_x, last_move_y, count)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
        return best_move, max_eval
    else:
        min_eval = float('inf')
        for move in moves:
            x, y = move
            board_copy = [row[:] for row in board]
            make_move(board_copy, x, y, player)
            _, eval_score = minimax(board_copy,
                                    get_available_moves(board_copy, last_move_x, last_move_y, get_grid_size(count)),
                                    depth - 1, True, comp, comp, human_color, last_move_x, last_move_y, count)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
        return best_move, min_eval


def evaluate(board, player, other_player):
    score = 0
    if player in get_xth_degree(board, 5):
        return 1000
    if other_player in get_xth_degree(board, 5):
        return -1000
    if player in get_xth_degree(board, 4):
        score += 100
    if other_player in get_xth_degree(board, 4):
        score -= 100
    if player in get_xth_degree(board, 3):
        score += 50
    if other_player in get_xth_degree(board, 3):
        score -= 50
    if player in get_xth_degree(board, 2):
        score += 25
    if other_player in get_xth_degree(board, 2):
        score -= 25
    return score


def get_xth_degree(board, x):
    row = len(board)
    col = len(board[0])
    for i in range(row):
        for j in range(col - x + 1):
            if board[i][j] != '_' and all(board[i][j + k] == board[i][j] for k in range(x)):
                return board[i][j]
    for j in range(col):
        for i in range(row - x + 1):
            if board[i][j] != '_' and all(board[i + k][j] == board[i][j] for k in range(x)):
                return board[i][j]
    for i in range(row - x + 1):
        for j in range(col - x + 1):
            if board[i][j] != '_' and all(board[i + k][j + k] == board[i][j] for k in range(x)):
                return board[i][j]
    for i in range(row - x + 1):
        for j in range(x - 1, col):
            if board[i][j] != '_' and all(board[i + k][j - k] == board[i][j] for k in range(x)):
                return board[i][j]
    return '_'


def play_ai_vs_ai(board):
    alpha_color = player_black
    mini_color = player_white
    play_alpha(board, alpha_color, mini_color)


def play_alpha(board, alpha_color, mini_color):
    curr = alpha_color
    # Set initial last move position (center or existing piece)
    last_move_x, last_move_y = 10, 10
    count = 0

    # Count existing pieces and find the most recent one
    for i in range(lines):
        for j in range(lines):
            if board[i][j] != '_':
                last_move_x, last_move_y = i, j
                count += 1

    while not is_terminal(board):
        draw(board)
        if curr == alpha_color:
            print("Alpha-Beta is thinking...")
            x, y = alphabeta_turn(board, alpha_color, mini_color, last_move_x, last_move_y, count)
            draw_gui_move(x, y, alpha_color)
            curr = mini_color
        else:
            print("Minimax is thinking...")
            x, y = computer_turn(board, mini_color, alpha_color, last_move_x, last_move_y, count)
            draw_gui_move(x, y, mini_color)
            curr = alpha_color
        last_move_x, last_move_y = x, y
        count += 1

    draw(board)
    winner = get_winner(board)
    if winner == alpha_color:
        print("Alpha-Beta wins!")
        canvas.create_text(canvas_size // 2, canvas_size - padding + 20, text="Alpha-Beta wins!", fill="red",
                           font=("Helvetica", 16, "bold"))
        window.update()
    elif winner == mini_color:
        print("Minimax wins!")
        canvas.create_text(canvas_size // 2, canvas_size - padding + 20, text="Minimax wins!", fill="red",
                           font=("Helvetica", 16, "bold"))
        window.update()
    else:
        print("It's a draw!")
        canvas.create_text(canvas_size // 2, canvas_size - padding + 20, text="It's a draw!", fill="red",
                           font=("Helvetica", 16, "bold"))
        window.update()


def alphabeta_turn(board, alpha_color, mini_color, last_move_x, last_move_y, count):
    moves = get_available_moves(board, last_move_x, last_move_y, get_grid_size(count))
    best_move, _ = alphabeta(board, moves, float('-inf'), float('inf'), get_depth(get_grid_size(count)) + 2, True,
                             alpha_color, mini_color, last_move_x, last_move_y, count)
    if best_move:
        x, y = best_move
        make_move(board, x, y, alpha_color)
        return best_move
    return None


def alphabeta(board, moves, alpha, beta, depth, maximizing_player, alpha_color, mini_color, last_move_x, last_move_y,
              count):
    if depth == 0 or is_terminal(board):
        return None, evaluate(board, alpha_color, mini_color)

    best_move = None
    if maximizing_player:
        max_eval = float('-inf')
        for move in moves:
            x, y = move
            board_copy = [row[:] for row in board]
            make_move(board_copy, x, y, alpha_color)
            _, eval_score = alphabeta(board_copy,
                                      get_available_moves(board_copy, last_move_x, last_move_y, get_grid_size(count)),
                                      alpha, beta, depth - 1, False, alpha_color, mini_color, last_move_x, last_move_y,
                                      count)
            if eval_score > max_eval:
                max_eval = eval_score
                best_move = move
            alpha = max(alpha, eval_score)
            if beta <= alpha:
                break
        return best_move, max_eval
    else:
        min_eval = float('inf')
        for move in moves:
            x, y = move
            board_copy = [row[:] for row in board]
            make_move(board_copy, x, y, mini_color)
            _, eval_score = alphabeta(board_copy,
                                      get_available_moves(board_copy, last_move_x, last_move_y, get_grid_size(count)),
                                      alpha, beta, depth - 1, True, alpha_color, mini_color, last_move_x, last_move_y,
                                      count)
            if eval_score < min_eval:
                min_eval = eval_score
                best_move = move
            beta = min(beta, eval_score)
            if beta <= alpha:
                break
        return best_move, min_eval