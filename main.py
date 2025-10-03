from turtle import  Screen
from paddle import Paddle
from ball import Ball
from score import Score
import time

SLEEP_TIME = 0.1

screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.listen()
screen.tracer(0)



r_paddle = Paddle((350,0))
l_paddle = Paddle((-350,0))
ball = Ball()
score = Score()


screen.onkey(r_paddle.up,"Up")
screen.onkey(r_paddle.down,"Down")
screen.onkey(l_paddle.up,"w")
screen.onkey(l_paddle.down,"s")


game = True
while game:
	time.sleep(SLEEP_TIME)
	screen.update()
	ball.move()
	
	#detect the collision with wall
	if ball.ycor() > 280 or ball.ycor() < -280:
		ball.bounce_y()
	
	#detect the collision with paddle
	if ball.xcor() > 320 and ball.distance(r_paddle) < 50:
		ball.bounce_x()
	elif ball.xcor() < -320 and  ball.distance(l_paddle) < 50:
		ball.bounce_x()
		
	#detect the r_miss
	elif ball.xcor() > 340:
		ball.ball_reset()
		score.l_point()
		SLEEP_TIME *= 0.9
		
	# detect the l_miss
	elif ball.xcor() < -340:
		ball.ball_reset()
		score.r_point()
		SLEEP_TIME *= 0.9



screen.exitonclick()















