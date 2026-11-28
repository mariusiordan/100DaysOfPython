from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

ryan_player = Paddle((350, 0))
silver_player = Paddle((-350, 0))
ball = Ball()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(ryan_player.go_up, "Up")
screen.onkey(ryan_player.go_down, "Down")
screen.onkey(silver_player.go_up, "w")
screen.onkey(silver_player.go_down, "s")

game_on = True
while game_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    #detect the collision with the ball
    if ball.ycor() > 280 or ball.ycor() < -280:
        #needs to bounce
        ball.bounce_y()

    #detect collision with the paddle
    if ball.distance(ryan_player) < 50 and ball.xcor() > 320 or ball.distance(silver_player) < 50 and ball.xcor() < -320:
        ball.bounce_x()

    #detect R paddle misses
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.p1_point()

    #detect L paddle misses
    if ball.xcor() < -380:
        ball.reset_position()
        scoreboard.p2_point()


screen.exitonclick()