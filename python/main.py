import tkinter as tk
import random
import math

WIDTH = 700
HEIGHT = 500
STEP = 4
GRID = 20

class UltraSnake:

    def __init__(self, root):
        self.root = root
        self.root.title("🐍 ULTRA SNAKE - Don Edition")

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT)
        self.canvas.pack()

        self.score = 0
        self.level = 1
        self.speed = 30
        self.paused = False

        self.snake = [(200,200),(180,200),(160,200)]
        self.dx = STEP
        self.dy = 0

        self.spawn_food()

        self.root.bind("<Key>", self.key)

        self.loop()

    def gradient_bg(self):
        self.canvas.delete("bg")
        for i in range(0, HEIGHT, 2):
            color = "#%02x%02x%02x" % (0, i//2, 40)
            self.canvas.create_rectangle(0,i,WIDTH,i+2,
                                         fill=color,
                                         outline="",
                                         tag="bg")

    def spawn_food(self):
        self.foodx = random.randint(0,WIDTH//GRID)*GRID
        self.foody = random.randint(0,HEIGHT//GRID)*GRID

        self.powerx = random.randint(0,WIDTH//GRID)*GRID
        self.powery = random.randint(0,HEIGHT//GRID)*GRID

    def particles(self,x,y):
        for _ in range(8):
            vx = random.randint(-5,5)
            vy = random.randint(-5,5)
            p = self.canvas.create_oval(x,y,x+5,y+5,fill="yellow")
            self.animate_particle(p,vx,vy,10)

    def animate_particle(self,p,vx,vy,life):
        if life <= 0:
            self.canvas.delete(p)
            return
        self.canvas.move(p,vx,vy)
        self.root.after(40,
            lambda:self.animate_particle(p,vx,vy,life-1))

    def key(self,e):
        if e.keysym == "space":
            self.paused = not self.paused
            return
        if e.keysym == "r":
            self.restart()
            return

        if e.keysym=="Left":
            self.dx=-STEP; self.dy=0
        if e.keysym=="Right":
            self.dx=STEP; self.dy=0
        if e.keysym=="Up":
            self.dy=-STEP; self.dx=0
        if e.keysym=="Down":
            self.dy=STEP; self.dx=0

    def move(self):
        hx,hy = self.snake[0]

        hx += self.dx
        hy += self.dy

        # ⭐ WRAP WALL
        if hx < 0: hx = WIDTH
        if hx > WIDTH: hx = 0
        if hy < 0: hy = HEIGHT
        if hy > HEIGHT: hy = 0

        self.snake.insert(0,(hx,hy))

        # ⭐ FOOD COLLISION
        if abs(hx-self.foodx) < GRID and abs(hy-self.foody) < GRID:
            self.score += 10
            self.particles(self.foodx,self.foody)
            self.spawn_food()
        elif abs(hx-self.powerx) < GRID and abs(hy-self.powery) < GRID:
            self.score += 30
            self.level += 1
            self.speed = max(10,self.speed-2)
            self.particles(self.powerx,self.powery)
            self.spawn_food()
        else:
            self.snake.pop()

    def draw(self):
        self.gradient_bg()
        self.canvas.delete("snake")

        self.canvas.create_oval(self.foodx,self.foody,
                                self.foodx+GRID,self.foody+GRID,
                                fill="lime")

        self.canvas.create_rectangle(self.powerx,self.powery,
                                     self.powerx+GRID,self.powery+GRID,
                                     fill="cyan")

        for x,y in self.snake:
            self.canvas.create_rectangle(x,y,x+GRID,y+GRID,
                                         fill="#ff3366",
                                         outline="#ff99aa",
                                         tag="snake")

        self.canvas.create_text(90,20,
                                text=f"Score:{self.score}",
                                fill="white",
                                font=("Arial",14))

        self.canvas.create_text(250,20,
                                text=f"Level:{self.level}",
                                fill="white",
                                font=("Arial",14))

    def loop(self):
        if not self.paused:
            self.move()
            self.draw()
        self.root.after(self.speed,self.loop)

    def restart(self):
        self.score = 0
        self.level = 1
        self.speed = 30
        self.snake = [(200,200),(180,200),(160,200)]
        self.spawn_food()

root = tk.Tk()
UltraSnake(root)
root.mainloop()