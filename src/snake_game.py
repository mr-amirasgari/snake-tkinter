from tkinter import *
from random import randint
import os
import sys


class Snake:
    def __init__(self):
        self.body_size = BODY_SIZE
        self.coordinates = []
        self.squares = []
        for i in range(0, BODY_SIZE):
            self.coordinates.append([0, 0])
        
        for x , y in self.coordinates:
            square = canves.create_rectangle(x, y, x+SPACE_SIZE,y+SPACE_SIZE, fill=SNAKE_COLOR,tag="snak")
            self.squares.append(square)
    





class Food:
    def __init__(self):
        x=randint(0, (GAME_WITH//SPACE_SIZE)-1)*SPACE_SIZE 
        y=randint(0, (GAME_HEIGHT//SPACE_SIZE)-1)*SPACE_SIZE
        self.coordinates =[x,y]
        canves.create_rectangle(x, y, x+SPACE_SIZE,y+SPACE_SIZE, fill=FOOD_COLOR,tag="food")





def next_turn(snake , food):
    x,y=snake.coordinates[0]
    if direction=="up":
        y-=SPACE_SIZE
    elif direction=="down":
        y+=SPACE_SIZE
    elif direction=="left":
        x-=SPACE_SIZE
    elif direction =="right":
        x+=SPACE_SIZE


    snake.coordinates.insert(0,[x,y])
    square=canves.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE ,fill=SNAKE_COLOR)
    snake.squares.insert(0,square)
    if x==food.coordinates[0]and y==food.coordinates[1]:
        global score
        score+=1
        label.config(text=f"Score:{score}")
        canves.delete("food")
        food=Food()
    else:
        del snake.coordinates[-1]
        canves.delete(snake.squares[-1])
        del snake.squares[-1]
    if check_game_over(snake):
        game_over()
    else:
        window.after(SLOWNESS,next_turn,snake,food)




def change_direction(new_dir):
    global direction
    if new_dir == "left":
        if direction !="right":
            direction=new_dir

    elif new_dir == "right":
        if direction !="left":
            direction=new_dir

    elif new_dir == "up":
        if direction !="down":
            direction=new_dir

    elif new_dir == "down":
        if direction !="up":
            direction=new_dir



def check_game_over(snake):
    x,y= snake.coordinates[0]
    if x<0 or x>GAME_WITH:
        return True
    if y<0 or y>GAME_HEIGHT:
        return True
    
    for sq in snake.coordinates[1:]:
        if x==sq[0]and y==sq[1]:
            return True
    return False



def game_over():
    canves.delete(ALL)
    canves.create_text(canves.winfo_width()/2,canves.winfo_height()/2,font=("Terminal",60),
                       text="GAME OVER!",fill="red",tag="gameover")


def restart_program() :
    path=sys.executable
    os.execl(path,path,*sys.argv)



GAME_WITH = 700
GAME_HEIGHT = 700
SPACE_SIZE = 50
SLOWNESS = 200
BODY_SIZE = 2
SNAKE_COLOR = "#33FFE8"
FOOD_COLOR = "red"
BACKGROUND_COLOR = "black"
score = 0
direction = "down"



window = Tk()
window.title("Snake Game")
window.resizable(False,False)
label = Label(window, text=f"Score:{score}",font=("Courier",30))
label.pack()



canves = Canvas(window , bg=BACKGROUND_COLOR , height=GAME_HEIGHT,width=GAME_WITH)
canves.pack()
restart = Button(window, text="RESTART",fg="red",command=restart_program)
restart.pack()
window.update()

window_width=window.winfo_width()
window_height=window.winfo_height()
screen_width=window.winfo_screenwidth()
screen_heighit=window.winfo_screenheight()

x = int((screen_width/2)-(window_width/2))
y = int ((screen_heighit/2)-(window_height/2))
window.geometry(f"{window_width}x{window_height}+{x}+{y}")


window.bind("<Left>",lambda evant: change_direction("left"))
window.bind("<Right>",lambda evant: change_direction("right"))
window.bind("<Up>",lambda evant:change_direction("up"))
window.bind("<Down>",lambda evant:change_direction("down"))

snake=Snake()

food=Food()

next_turn(snake,food)

window.mainloop()
