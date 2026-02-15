from flask import Flask, render_template, request

import os
app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

# ---------------- SUDOKU SOLVER ---------------- #

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

def is_valid(board, num, pos):
    row, col = pos

    # Check row
    for j in range(9):
        if board[row][j] == num and col != j:
            return False

    # Check column
    for i in range(9):
        if board[i][col] == num and row != i:
            return False

    # Check 3x3 box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False

    return True

def solve(board):
    find = find_empty(board)
    if not find:
        return True

    row, col = find

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False

# ---------------- ROUTES ---------------- #

@app.route("/", methods=["GET", "POST"])
def home():
    board = [[0]*9 for _ in range(9)]
    message = ""

    if request.method == "POST":
        for i in range(9):
            for j in range(9):
                value = request.form.get(f"cell{i}{j}")
                board[i][j] = int(value) if value and value.isdigit() else 0

        if solve(board):
            message = "🎉 Sudoku Solved Successfully!"
        else:
            message = "❌ No solution exists!"

    return render_template("index.html", board=board, message=message)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
