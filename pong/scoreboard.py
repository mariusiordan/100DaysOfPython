
from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()

        self.p1_score = 0
        self.p2_score = 0

        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()

        # Draw center line
        self.goto(0, 300)
        self.setheading(270)
        self.pensize(5)

        for _ in range(30):
            self.pendown()
            self.forward(10)
            self.penup()
            self.forward(10)

        # Game title
        self.goto(0, 260)
        self.write(
            "PONG",
            align="center",
            font=("Courier", 24, "bold")
        )

        # Player 1 score
        self.goto(-100, 200)
        self.write(
            self.p1_score,
            align="center",
            font=("Courier", 80, "normal")
        )

        # Player 2 score
        self.goto(100, 200)
        self.write(
            self.p2_score,
            align="center",
            font=("Courier", 80, "normal")
        )

    def p1_point(self):
        self.p1_score += 1
        self.update_scoreboard()

    def p2_point(self):
        self.p2_score += 1
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)

        if self.p1_score == 10:
            winner = "PLAYER 1 WINS!"
        else:
            winner = "PLAYER 2 WINS!"

        self.write(
            winner,
            align="center",
            font=("Courier", 30, "bold")
        )

        self.goto(0, -50)
        self.write(
            "GAME OVER",
            align="center",
            font=("Courier", 20, "normal")
        )

        self.goto(0, -150)
        self.write(
            "Press B to restart",
            align="center",
            font=("Courier", 20, "normal")
        )

    def reset_score(self):
        self.p1_score = 0
        self.p2_score = 0
        self.update_scoreboard()
