
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

ryan_player = Paddle((350, 0))
silver_player = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

game_on = True


# Keyboard controls
screen.listen()
screen.onkey(ryan_player.go_up, "Up")
screen.onkey(ryan_player.go_down, "Down")
screen.onkey(silver_player.go_up, "w")
screen.onkey(silver_player.go_down, "s")


# Restart function
def restart_game():
    global game_on
    ryan_player.reset_position((350, 0))
    silver_player.reset_position((-350, 0))

    if not game_on:
        ball.restart()
        scoreboard.reset_score()
        game_on = True
        screen.update()


screen.onkey(restart_game, "b")


# Main game loop
def game_loop():
    global game_on

    if game_on:
        ball.move()

        # Detect collision with top and bottom walls
        if ball.ycor() > 280 or ball.ycor() < -280:
            ball.bounce_y()

        # Detect collision with paddles
        if (
            (ball.distance(ryan_player) < 50 and ball.xcor() > 320)
            or
            (ball.distance(silver_player) < 50 and ball.xcor() < -320)
        ):
            ball.bounce_x()

        # Right paddle misses
        if ball.xcor() > 380:
            ball.reset_position()
            scoreboard.p1_point()

        # Left paddle misses
        if ball.xcor() < -380:
            ball.reset_position()
            scoreboard.p2_point()

        # Check if a player reaches 10 points
        if scoreboard.p1_score == 10 or scoreboard.p2_score == 10:
            game_on = False
            scoreboard.game_over()

    screen.update()

    # Schedule next game update
    if game_on:
        screen.ontimer(game_loop, int(ball.move_speed * 1000))
    else:
        screen.ontimer(game_loop, 50)


game_loop()
screen.exitonclick()
