# pookalam_flower_tradition.py
# A traditional-looking Pookalam (floral rangoli) drawn with Python turtle.
# No external libraries required. Just run with:  python pookalam_flower_tradition.py

import turtle as T
import math

# ---------- Utility helpers ----------

def jump(t, x, y):
    """Move turtle to (x,y) without drawing."""
    t.penup(); t.goto(x, y); t.pendown()


def circle(t, r, color_fill=None, color_edge=None, steps=None):
    """Draw a filled or unfilled circle."""
    if color_edge: t.pencolor(color_edge)
    if color_fill: t.fillcolor(color_fill)
    if color_fill:
        t.begin_fill()
    if steps:
        a = 360/steps
        for _ in range(steps):
            t.forward(2*math.pi*r/steps)
            t.left(a)
    else:
        t.circle(r)
    if color_fill:
        t.end_fill()


def ring(t, r_inner, r_outer, color_fill, edge=None, steps=360):
    t.penup()
    t.home()   # goes to (0,0) and heading east (default)
    t.pendown()
    """Draw a filled ring between r_inner and r_outer."""
    t.pencolor(edge or color_fill)
    t.fillcolor(color_fill)
    t.begin_fill()

    # Outer boundary
    t.penup(); t.goto(0, -r_outer); t.pendown()
    t.setheading(0)
    for _ in range(steps):
        t.forward(2 * math.pi * r_outer / steps)
        t.left(360 / steps)

    # Inner boundary (drawn clockwise to create hole)
    t.goto(0, -r_inner)  
    t.setheading(0)
    for _ in range(steps):
        t.forward(2 * math.pi * r_inner / steps)
        t.left(360 / steps)

    t.end_fill()


def petal(t, r, width, angle, color_fill, edge=None):
    """Draw a single petal shape using circular arcs."""
    t.pencolor(edge or color_fill)
    t.fillcolor(color_fill)
    t.begin_fill()
    for _ in range(2):
        t.circle(r, angle, steps=120)
        t.left(180-angle)
    t.end_fill()


def petal_ring(t, count, base_radius, arc_radius, angle, color_fill, edge=None, rotate=0):
    """Draw a ring of petals around the center."""
    t.setheading(rotate)
    for i in range(count):
        t.penup(); t.goto(0, 0); t.pendown()
        t.setheading(rotate + i*360/count)
        t.forward(base_radius)
        t.right(90)
        petal(t, arc_radius, width=0, angle=angle, color_fill=color_fill, edge=edge)


def diya(t, size, fill='#f5d142', edge='#6b3e0b'):
    """Draw a small diya (lamp) with flame."""
    # Base of diya
    t.pencolor(edge)
    t.fillcolor(fill)
    t.begin_fill()
    t.setheading(0)
    for _ in range(2):
        t.circle(size, 90)
        t.circle(size/2, 90)
    t.end_fill()
    # Flame
    t.penup(); t.left(90); t.forward(size*0.9); t.pendown()
    t.fillcolor('#ff9933'); t.pencolor('#cc7a00')
    t.begin_fill()
    for _ in range(2):
        t.circle(size*0.5, 60, steps=60)
        t.left(120)
    t.end_fill()


def diya_ring(t, r, count=8, size=18, rotate=0):
    """Place diyas evenly around a circle."""
    for i in range(count):
        angle = rotate + i*360/count
        rad = math.radians(angle)
        x = r*math.cos(rad)
        y = r*math.sin(rad)
        t.penup(); t.goto(x, y); t.pendown()
        t.setheading(angle-90)
        diya(t, size)


def dotted_border(t, r, gap=10, dot=6, color='#4a0404'):
    """Draw a dotted border around radius r."""
    t.pencolor(color)
    for ang in range(0, 360, gap):
        rad = math.radians(ang)
        x = r*math.cos(rad)
        y = r*math.sin(rad)
        t.penup(); t.goto(x, y); t.pendown()
        t.dot(dot)


def flower_petal(t, r, angle, color_fill, edge=None):
    """Draw a single petal (simpler shape)."""
    t.pencolor(edge or color_fill)
    t.fillcolor(color_fill)
    t.begin_fill()
    t.circle(r, angle)
    t.left(180 - angle)
    t.circle(r, angle)
    t.left(180 - angle)
    t.end_fill()


def flower_ring(t, count, base_radius, petal_r, angle, color_fill, edge=None, rotate=0):
    """Draw multiple petals in a circular arrangement."""
    t.setheading(rotate)
    for i in range(count):
        t.penup(); t.goto(0, 0); t.pendown()
        t.setheading(rotate + i*360/count)
        t.forward(base_radius)
        t.right(90)
        flower_petal(t, petal_r, angle, color_fill, edge)

def dotted_border1(t, r, gap=15, gif="vilakggiiff2.gif"):
    """Draw a border using a GIF instead of dots."""
    screen = t.getscreen()
    screen.addshape(gif)  # register gif as a turtle shape
    t.shapesize(20, 20)
    for ang in range(0, 360, gap):
        rad = math.radians(ang)
        x = r * math.cos(rad)
        y = r * math.sin(rad)

        dot_turtle = T.Turtle(visible=False)
        dot_turtle.shape(gif)
        dot_turtle.penup()
        dot_turtle.goto(x, y)
        dot_turtle.setheading(ang)   # rotate to face outward
        dot_turtle.showturtle()
def draw_square(t, x, y, size, color):
    """
    Draws a single filled square.
    - t: The turtle object.
    - x, y: The center coordinates of the square.
    - size: The side length of the square.
    - color: The fill color of the square.
    """
    t.penup()
    t.goto(x - size / 2, y - size / 2) # Move to the bottom-left corner
    t.pendown()
    t.color(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()
    t.penup()

def draw_yellow_star(t, center_x, center_y):
    """
    Draws the 8-pointed yellow star.
    """
    num_points = 8
    outer_radius_star = 210
    inner_radius_star = 150
    point_angle = 360 / num_points
    
    for i in range(num_points):
        # Calculate vertices for each triangular point of the star
        angle = i * point_angle
        
        p1 = (
            center_x + outer_radius_star * math.cos(math.radians(angle)),
            center_y + outer_radius_star * math.sin(math.radians(angle))
        )
        p2 = (
            center_x + inner_radius_star * math.cos(math.radians(angle + 22.5)),
            center_y + inner_radius_star * math.sin(math.radians(angle + 22.5))
        )
        p3 = (
            center_x + inner_radius_star * math.cos(math.radians(angle - 22.5)),
            center_y + inner_radius_star * math.sin(math.radians(angle - 22.5))
        )
        draw_filled_polygon(t, [p1, p2, p3], "#F88509")

def draw_filled_polygon(t, points, color):
    """
    Draws a filled polygon given a list of vertex coordinates.
    """
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for point in points:
        t.goto(point)
    t.goto(points[0]) # Go back to the start to close the shape
    t.end_fill()
    t.penup()

def center_gif(gif="vilakggiiff2.gif"):
    """Place a GIF image at the center of the screen."""
    center_turtle = T.Turtle(visible=False)
    screen = center_turtle.getscreen()
    screen.addshape(gif)
    center_turtle.shape(gif)
    center_turtle.penup()
    center_turtle.goto(0, 0)
    center_turtle.showturtle()
    return center_turtle

# ---------- Main drawing ----------

def draw_pookalam():
    screen = T.Screen()
    screen.title('Traditional Pookalam — Onam')
    screen.setup(width=900, height=900)
    screen.bgcolor('#fff8e7')  # soft cream background

    t = T.Turtle(visible=False)
    t.speed(0)  
    T.tracer(1,0) # fastest drawing, still animated
    t.pensize(2)

    # --- Define traditional colors ---
    saffron = '#ff9933'
    maroon  = '#6b0f1a'
    yellow  = '#ffd400'
    green   = '#0b8457'
    white   = '#ffffff'
    pink    = '#ff4da6'
    magenta = '#d10063'
    leaf    = '#2f9e44'
    red     = '#ff0000'
   
    # --- Step 1: Outer floral ring ---
    ring(t, 340, 360,"#922935" )                          # thick maroon border
    dotted_border(t, 350, gap=8, dot=6, color=white) 

  # dotted white edging

    # --- Step 2: Concentric colored rings ---
    ring(t, 310, 340, saffron)   # saffron band
    flower_ring(t, count=36, base_radius=320, petal_r=38, angle=60, color_fill="#5005dc", edge='#5005dc')
    ring(t, 280, 310, yellow)    # yellow band
     # --- Design Parameters ---
    center_x, center_y = 0, 0
    num_rings = 5       # Number of concentric checkered rings
    squares_per_ring = 72 # Number of squares in each ring
    square_size = 15    # The size of each small square
    start_radius = 250  # Radius of the innermost ring of the pattern
    ring_gap = square_size # Gap between each ring

    # --- Color Palette (inspired by the image) ---
    colors = ["#D32F2F", "#FFC107", "#8D6E63", "#FFA000", "#F57C00"]

    # --- Drawing Logic ---
    # Loop through each concentric ring
    for ring_index in range(num_rings):
        current_radius = start_radius + (ring_index * ring_gap)
        
        # Loop to draw each square in the current ring
        for i in range(squares_per_ring):
            angle = (360 / squares_per_ring) * i
            
            # Convert polar coordinates (angle, radius) to Cartesian (x, y)
            x = center_x + current_radius * math.cos(math.radians(angle))
            y = center_y + current_radius * math.sin(math.radians(angle))
            
            # Alternate colors to create the checkered pattern
            # The color depends on both the ring and the position within the ring
            color_index = (i + ring_index) % len(colors)
            
            # Draw the individual square
            draw_square(t, x, y, square_size, colors[color_index])
    ring(t, 250, 280, red)     #red band

    # --- Step 3: Leaf petal ring ---
    petal_ring(t, count=48, base_radius=260, arc_radius=30, angle=70, color_fill=leaf, edge='#1d6b2e')

    # --- Step 4: Inner maroon ring 
    ring(t, 210, 250,"#5C0CC4")
    ring(t, 0, 210,"#e1ba1e")
    # --- Step 5: Pink floral ring ---
    
  
    petal_ring(t, count=24, base_radius=180, arc_radius=80, angle=70, color_fill=pink, edge=magenta)
    draw_yellow_star(t, 0,0)
    #diya_ring.....
    diya_ring(t, r=225, count=24, size=16)
    # --- Step 6: Yellow flower with maroon edges ---
    
    flower_ring(t, count=8, base_radius=90, petal_r=50, angle=80, color_fill=red, edge=maroon, rotate=35)
    flower_ring(t, count=8, base_radius=90, petal_r=50, angle=80, color_fill=yellow, edge=maroon, rotate=12)

    # --- Step 7: Inner saffron ring ---
    ring(t, 0, 90,saffron)

    # --- Step 8: Central flower ---
    flower_ring(t, count=8, base_radius=0, petal_r=60, angle=100, color_fill="#0c8a3a", edge=maroon)
    flower_ring(t, count=8, base_radius=0, petal_r=40, angle=100, color_fill="#d91778", edge=magenta, rotate=22)

    # --- Step 9: Final central dot ---
    t.penup(); t.goto(0, -18); t.pendown(); t.setheading(0)
    circle(t, 18, color_fill=green, color_edge=maroon, steps=90)
        # --- Step 9: Final central dot ---
    t.penup(); t.goto(0, -18); t.pendown(); t.setheading(0)
    circle(t, 18, color_fill=green, color_edge=maroon, steps=90)

  

    screen.mainloop()


    screen.mainloop()


if __name__ == "__main__":
    draw_pookalam()
