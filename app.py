from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

board = [""] * 9
current_player = "X"
winning_line = None


def check_winner():
    global winning_line

    lines = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for line in lines:
        a, b, c = line

        if board[a] != "" and board[a] == board[b] and board[b] == board[c]:
            winning_line = line
            return board[a]

    winning_line = None
    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/state")
def get_state():
    winner = check_winner()

    return jsonify({
        "board": board,
        "current_player": current_player,
        "winner": winner,
        "draw": winner is None and all(board),
        "winning_line": winning_line
    })


@app.route("/move", methods=["POST"])
def move():
    global current_player

    data = request.get_json()

    if not data or "index" not in data:
        return jsonify({"error": "Invalid index"}), 400

    pos = data["index"]

    if not isinstance(pos, int):
        return jsonify({"error": "Invalid index"}), 400

    if pos < 0 or pos > 8:
        return jsonify({"error": "Invalid index"}), 400

    if board[pos] != "":
        winner = check_winner()

        return jsonify({
            "board": board,
            "current_player": current_player,
            "winner": winner,
            "draw": winner is None and all(board),
            "winning_line": winning_line
        })

    if check_winner():
        winner = check_winner()

        return jsonify({
            "board": board,
            "current_player": current_player,
            "winner": winner,
            "draw": winner is None and all(board),
            "winning_line": winning_line
        })

    board[pos] = current_player

    winner = check_winner()

    if winner is None and not all(board):
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    return jsonify({
        "board": board,
        "current_player": current_player,
        "winner": winner,
        "draw": winner is None and all(board),
        "winning_line": winning_line
    })


@app.route("/reset", methods=["POST"])
def reset():
    global board
    global current_player
    global winning_line

    board = [""] * 9
    current_player = "X"
    winning_line = None

    return jsonify({
        "board": board,
        "current_player": current_player,
        "winner": None,
        "draw": False,
        "winning_line": None
    })


if __name__ == "__main__":
    app.run(debug=True)