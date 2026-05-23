import turtle

def print_turtle_coords(x, y):
    # Turtle automatically passes the x and y coordinates to this function
    print(f"Turtle Clicked at: X={x}, Y={y}")

# Set up the screen
screen = turtle.Screen()
screen.setup(width=400, height=400)
screen.title("Turtle Coordinate Finder")

# Bind the left mouse click to the function
screen.onscreenclick(print_turtle_coords)

# Keep the window open
turtle.done()