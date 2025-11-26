from tkinter import * 
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, NavigationToolbar2Tk)

# Function to create plot inside Tkinter module:
def plot():

    # Creating Figure Widget
    fig = Figure(figsize = (5, 5), dpi = 100)

    # Strictly-increasing plot
    y = [i*2 for i in range(101)]

    # Adding plots
    plot1 = fig.add_subplot(111)

    plot1.plot(y)

    # Creating canvass using FigureCanvasTkAgg()
    canvas = FigureCanvasTkAgg(fig, master = window)  
    canvas.draw()

    canvas.get_tk_widget().pack()

    # Creating Toolbar using Matplotlib
    toolbar = NavigationToolbar2Tk(canvas,window)

    toolbar.update()

    canvas.get_tk_widget().pack()

# Creating main Tkinter Window
window = Tk()

# Setting up Window widget 
window.title('Integrating plots using Matplotlib and Tkinter')

# Setting window-geometry
window.geometry("500x500")

plot_button = Button(master = window, 
                     command = plot,
                     height = 2, 
                     width = 10,
                     text = "Plot")

# Place the button in the middle
plot_button.pack()

# Tkinter starter code
window.mainloop()

