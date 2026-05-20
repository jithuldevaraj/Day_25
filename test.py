import turtle

ins_screen = turtle.Screen()
ins_screen.bgcolor("lightblue")
ins_screen.setup(width=800, height=500)

ins_canvas = ins_screen.getcanvas()

city = ins_screen.textinput("Enter a city", "What city do you live in?")
name = ins_screen.textinput("Name", "What's your name?")

# Create a turtle to write the text
writer = turtle.Turtle()
writer.hideturtle()  # Hide the turtle arrow
writer.penup()  # Don't draw lines while moving

# Write the name and city to the screen
writer.goto(0, 50)  # Position for name
writer.write(f"Name: {name}", align="center", font=("Arial", 16, "bold"))

writer.goto(0, 0)  # Position for city
writer.write(f"City: {city}", align="center", font=("Arial", 16, "bold"))


print(type(ins_canvas))


ins_screen.mainloop()