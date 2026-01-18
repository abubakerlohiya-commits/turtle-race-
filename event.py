import turtle

screen=turtle.Screen()
pen=turtle.Turtle()
screen.bgcolor("sky blue")

def go_up():
 pen.setheading(90)
 
def go_forward():
  pen.forward(50)
  
def go_down():
  pen.setheading(-90)
  
def go_left():
  pen.setheading(180)
  
def go_right():
  pen.setheading(0)
  
screen.listen()

screen.onkey(go_up,"w")

screen.onkey(go_down,"s")

screen.onkey(go_right,"d")

screen.onkey(go_left,"a")
 
screen.onkey(go_forward,"t")

def square():
  for i in range(4):
    pen.left(90)
    pen.forward(50)
    
screen.onkey(square,"u")

def move(x,y):
  pen.up()
  pen.goto(x,y)
  pen.down()
  
screen.onclick(move)

def draw(x,y):
  pen.goto(x,y)
  
pen.ondrag(draw)


  
