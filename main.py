print("Hello World")

school = "SUNDERLAND"

def low(text):
    return text.lower()
result = low(school)
print(result)

from tkinter import *
root = Tk()

class CanvasDemo:
    def __init__(self):
        window = Tk()                      # Create a window
        window.title("Canvas Demo")        # Set the title

        # Create canvas
        self.canvas = Canvas(window, width=200, height=100, bg="white")
        self.canvas.pack()

        # Create button frame
        frame = Frame(window)
        frame.pack()

        # Buttons
        Button(frame, text="Rectangle", command=self.displayRect).pack(side=LEFT)
        Button(frame, text="Oval", command=self.displayOval).pack(side=LEFT)
        Button(frame, text="Arc", command=self.displayArc).pack(side=LEFT)
        Button(frame, text="Polygon", command=self.displayPolygon).pack(side=LEFT)
        Button(frame, text="Line", command=self.displayLine).pack(side=LEFT)
        Button(frame, text="String", command=self.displayString).pack(side=LEFT)
        Button(frame, text="Clear", command=self.clearCanvas).pack(side=LEFT)

        window.mainloop()  # Event loop

    # Display a rectangle
    def displayRect(self):
        self.canvas.create_rectangle(10, 10, 190, 90, tags="rect")

    # Display an oval
    def displayOval(self):
        self.canvas.create_oval(10, 10, 190, 90, fill="red", tags="oval")

    # Display an arc
    def displayArc(self):
        self.canvas.create_arc(10, 10, 190, 90, start=0, extent=90,
                               width=8, fill="red", tags="arc")

    # Display a polygon
    def displayPolygon(self):
        self.canvas.create_polygon(10, 10, 190, 90, 30, 50, tags="polygon")

    # Display a line
    def displayLine(self):
        self.canvas.create_line(10, 10, 190, 90, fill="red", tags="line")
        self.canvas.create_line(10, 90, 190, 10, width=9,
                                arrow="last", activefill="blue", tags="line")

    # Display a string
    def displayString(self):
        self.canvas.create_text(60, 40, text="Hi, I am a string",
                                font="Times 10 bold underline", tags="string")

    # Clear the canvas
    def clearCanvas(self):
        self.canvas.delete("rect", "oval", "arc", "polygon", "line", "string")


# Run the GUI
CanvasDemo()


from tkinter import *

class WidgetsDemo:
    def __init__(self):
        root = Tk()                     # Create a window
        root.title("Widgets Demo")      # Set a title

        # Label
        label = Label(root, text="Enter your name:")
        label.grid(row=1, column=0, padx=5, pady=5)

        # Text field
        self.name = StringVar()
        entryName = Entry(root, textvariable=self.name)
        entryName.grid(row=1, column=1, padx=5, pady=5)

        # Button
        btGetName = Button(root, text="Get Name", command=self.processButton)
        btGetName.grid(row=1, column=2, padx=5, pady=5)

        root.mainloop()  # Event loop

    def processButton(self):
        print("Your name is " + self.name.get())


# Run the app
WidgetsDemo()
