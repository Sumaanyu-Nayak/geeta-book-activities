import tkinter as tk
from tkinter import ttk
import turtle

class EmojiDrawerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Emoji Turtle Drawer")
        self.root.geometry("800x700")
        
        # Create button frame
        button_frame = ttk.Frame(root, padding="10")
        button_frame.pack(side=tk.TOP, fill=tk.X)
        
        # Define emojis with their drawing functions
        self.emojis = [
            ("😊 Happy", self.draw_happy_face),
            ("😢 Sad", self.draw_sad_face),
            ("😎 Cool", self.draw_cool_face),
            ("❤️ Heart", self.draw_heart),
            ("⭐ Star", self.draw_star)
        ]
        
        # Create buttons for each emoji
        for emoji_name, draw_func in self.emojis:
            btn = ttk.Button(button_frame, text=emoji_name, 
                           command=lambda f=draw_func: self.draw_emoji(f))
            btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = ttk.Button(button_frame, text="Clear Canvas", 
                              command=self.clear_canvas)
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Create turtle canvas
        self.canvas = tk.Canvas(root, width=780, height=600, bg="white")
        self.canvas.pack(padx=10, pady=10)
        
        # Setup turtle
        self.screen = turtle.TurtleScreen(self.canvas)
        self.screen.bgcolor("white")
        self.t = turtle.RawTurtle(self.screen)
        self.t.speed(3)
        # self.t.hideturtle()
    
    def clear_canvas(self):
        """Clear the turtle canvas"""
        self.t.clear()
        self.t.penup()
        self.t.home()
        self.t.pendown()
    
    def draw_emoji(self, draw_function):
        """Draw the selected emoji"""
        self.clear_canvas()
        draw_function()
        self.t.hideturtle()
    
    def draw_happy_face(self):
        """Draw a happy smiley face"""
        # Face circle
        self.t.penup()
        self.t.goto(0, -100)
        self.t.pendown()
        self.t.color("gold")
        self.t.begin_fill()
        self.t.circle(100)
        self.t.end_fill()
        
        # Left eye
        self.t.penup()
        self.t.goto(-40, 30)
        self.t.pendown()
        self.t.color("black")
        self.t.begin_fill()
        self.t.circle(10)
        self.t.end_fill()
        
        # Right eye
        self.t.penup()
        self.t.goto(40, 30)
        self.t.pendown()
        self.t.begin_fill()
        self.t.circle(10)
        self.t.end_fill()

        
        # Smile
        self.t.penup()
        self.t.goto(-50, 0)
        self.t.pendown()
        self.t.pensize(3)
        self.t.setheading(-60)
        self.t.circle(60, 120)
        self.t.pensize(1)
        
        self.t.penup()
        self.t.goto(0, 110)
        self.t.pendown()
    
    def draw_sad_face(self):
        """Draw a sad face"""
        # Face circle
        self.t.penup()
        self.t.goto(0, -100)
        self.t.pendown()
        self.t.color("lightblue")
        self.t.begin_fill()
        self.t.circle(100)
        self.t.end_fill()
        
        # Left eye
        self.t.penup()
        self.t.goto(-40, 30)
        self.t.pendown()
        self.t.color("black")
        self.t.begin_fill()
        self.t.circle(10)
        self.t.end_fill()
        
        # Right eye
        self.t.penup()
        self.t.goto(40, 30)
        self.t.pendown()
        self.t.begin_fill()
        self.t.circle(10)
        self.t.end_fill()
        
        # Sad mouth
        self.t.penup()
        self.t.goto(-50, -30)
        self.t.pendown()
        self.t.pensize(3)
        self.t.setheading(-120)
        self.t.circle(-60, 120)
        self.t.pensize(1)
        
        # Tear
        self.t.penup()
        self.t.goto(45, 20)
        self.t.pendown()
        self.t.color("blue")
        self.t.begin_fill()
        self.t.circle(5)
        self.t.end_fill()
    
    def draw_cool_face(self):
        """Draw a cool face with sunglasses"""
        # Face circle
        self.t.penup()
        self.t.goto(0, -100)
        self.t.pendown()
        self.t.color("yellow")
        self.t.begin_fill()
        self.t.circle(100)
        self.t.end_fill()
        
        # Sunglasses - left lens
        self.t.penup()
        self.t.goto(-60, 40)
        self.t.pendown()
        self.t.color("black")
        self.t.begin_fill()
        for _ in range(2):
            self.t.forward(40)
            self.t.right(90)
            self.t.forward(30)
            self.t.right(90)
        self.t.end_fill()
        
        # Sunglasses - right lens
        self.t.penup()
        self.t.goto(20, 40)
        self.t.pendown()
        self.t.begin_fill()
        for _ in range(2):
            self.t.forward(40)
            self.t.right(90)
            self.t.forward(30)
            self.t.right(90)
        self.t.end_fill()
        
        # Bridge
        self.t.penup()
        self.t.goto(-20, 35)
        self.t.pendown()
        self.t.pensize(3)
        self.t.forward(40)
        self.t.pensize(1)
        
        # Smile
        self.t.penup()
        self.t.goto(-40, -10)
        self.t.pendown()
        self.t.pensize(3)
        self.t.setheading(-60)
        self.t.circle(50, 120)
        self.t.pensize(1)
    
    def draw_heart(self):
        """Draw a heart"""
        self.t.color("red")
        self.t.pensize(3)
        self.t.penup()
        self.t.goto(0, 0)
        self.t.pendown()
        self.t.begin_fill()
        self.t.left(140)
        self.t.forward(113)
        self.t.circle(-90, 200)
        self.t.setheading(60)
        self.t.circle(-90, 200)
        self.t.forward(113)
        self.t.end_fill()
        self.t.pensize(1)
        self.t.setheading(0)
    
    def draw_star(self):
        """Draw a star"""
        self.t.color("gold")
        self.t.penup()
        self.t.goto(0, -50)
        self.t.pendown()
        self.t.begin_fill()
        for _ in range(5):
            self.t.forward(100)
            self.t.right(144)
        self.t.end_fill()

def main():
    root = tk.Tk()
    app = EmojiDrawerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
