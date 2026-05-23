import tkinter as tk

def print_tkinter_coords(event):
    # Tkinter passes an 'event' object containing the x and y properties
    print(f"Tkinter Clicked at: X={event.x}, Y={event.y}")

# Set up the window
root = tk.Tk()
root.geometry("400x400")
root.title("Tkinter Coordinate Finder")

# Bind the left mouse button ("<Button-1>") to the function
root.bind("<Button-1>", print_tkinter_coords)

# Keep the window open
root.mainloop()