# Sorting Algorithm project

import tkinter as tk
from tkinter import ttk
import copy
import random

# Start with a random array for Start, which is the starting order of the list of integers that the user sorts
global Start 
Start = []
while True:
    for i in range(0, 5):
        Start.append(random.randrange(1, 10))
    if not Start[0] <= Start[1] <= Start[2] <= Start[3] <= Start[4]:
                break

#Copying start onto A which records the current order of the integers as it changes
global A 
A = copy.copy(Start)
A.append(0)

hold = "hold"     # What value is initially being held in the hold tile
lastclick = " "   # Last clicked tile value
global Sort
Sort = 1 # The type of sorting algorithm currently displayed

# Explanations of each sorting method
Explan = ["Use the hold button to make these swaps and give it a try! ",
          "Bubble sort goes through the list swapping adjacent elements until it makes a full pass without any swaps. ",
          "Selection sort looks for the smallest value in the list, swaps it with the first value, and then repeats for the second value with the values to its left. ",
          "Insertion sort starts with the second value and moves towards the front of the list swapping adjacent elements until it finds a values which the second value greater than. It then repeats the process for the third entry and so on. "]

view = tk.Tk()    # Initialize/open the window
view.title("Sorting Algorithm Visualization")   # Give the window a title
view.geometry("640x480")           # Set the size of the window
view.minsize(640, 480)

frame = ttk.Frame(view, padding=10) # Creating the frame container which is inside the view container and holds widgets, padding refers to margin size.
frame.pack(side="top")                        # This frame is for most of the buttons.
base = ttk.Frame(view, padding=5)  # This frame is for the next and quit buttons and the explainer text.
base.pack(side="bottom")

# Defining what happens when any of the buttons are clicked
def buttonclick(i):
    global lastclick, A, hold, btn0, btn1, btn2, btn3, btn4, Start, success
    if lastclick == " ":     # Records the tile value clicked so it can be recorded onto the next tile clicked
        lastclick = A[i]
        
    elif i == 0:             # Maps the value of the last tile clicked onto the first tile and updates the tile image, also resets last click
        btn0.configure(text=lastclick)
        A[i] = lastclick
        lastclick = " "

    elif i == 1:             # Same but for 2nd tile
        btn1.configure(text=lastclick)
        A[i] = lastclick
        lastclick = " "

    elif i == 2:             # Same but for 3rd tile
        btn2.configure(text=lastclick)
        A[i] = lastclick
        lastclick = " "

    elif i == 3:             # Same but for 4th tile
        btn3.configure(text=lastclick)
        A[i] = lastclick
        lastclick = " "

    elif i == 4:             # Same but for 5th tile
        btn4.configure(text=lastclick)
        A[i] = lastclick
        lastclick = " "

    else:             # Same but for hold tile
        btnhold.configure(text=lastclick)
        hold = lastclick
        A[5] = hold
        lastclick = " "

    # Checking if the list is in order and if so displaying a success message
    if A[0] <= A[1] <= A[2] <= A[3] <= A[4] and Start[0] in A and Start[1] in A and Start[2] in A and Start[3] in A and Start[4] in A:      # What happens when the list is sorted successfully
        success = ttk.Label(base, text="Sorting Complete", font=("Arial", 20, "bold"), justify="center")
        success.pack(side="bottom", anchor="center", expand=True, pady=10)

# Defining what occurs when the list order is reset, changing it back to the order held in the start array
def resetbutton():
    global A, hold, lastclick, Start
    A = copy.copy(Start)
    A.append(0)
    hold = "hold"
    lastclick = " "

    btn0.configure(text=Start[0])
    btn1.configure(text=Start[1])
    btn2.configure(text=Start[2])
    btn3.configure(text=Start[3])
    btn4.configure(text=Start[4])
    btnhold.configure(text=hold)

# Changes the description of the sorting algorithm that is displayed and it cycles every time the button is pressed
def switchsorting():
    global Sort, success
    if Sort == 3:
        Sort = 1
    else:
        Sort = Sort + 1
    sortexplan.configure(text=(Explan[Sort]+Explan[0]))

    success.pack_forget()
    
    while True:
        for i in range(0, 5):
            Start[i] = random.randrange(1, 9)
        if not Start[0] <= Start[1] <= Start[2] <= Start[3] <= Start[4]:
            break
    A = copy.copy(Start)
    A.append(0)
    resetbutton()


# Creating button 1
btn0 = ttk.Button(frame, text=A[0], command=lambda: buttonclick(0))
btn0.pack(side="left", anchor="center", fill="y", expand=True)

# Creating button 2
btn1 = ttk.Button(frame, text=A[1], command=lambda: buttonclick(1))
btn1.pack(side="left", anchor="center", fill="y", expand=True)

# Creating button 3
btn2 = ttk.Button(frame, text=A[2], command=lambda: buttonclick(2))
btn2.pack(side="left", anchor="center", fill="y", expand=True)

# Creating button 4
btn3 = ttk.Button(frame, text=A[3], command=lambda: buttonclick(3))
btn3.pack(side="left", anchor="center", fill="y", expand=True)

# Creating button 5
btn4 = ttk.Button(frame, text=A[4], command=lambda: buttonclick(4))
btn4.pack(side="left", anchor="center", fill="y", expand=True)

# Creating the hold button
btnhold = ttk.Button(frame, text=hold, command=lambda: buttonclick(-1))
btnhold.pack(side="top", anchor="center", fill="y", pady=30, ipady=15)

# Creating the reset button
btnreset = ttk.Button(frame, text="Reset", command=resetbutton)
btnreset.pack(side="bottom", anchor="center", fill="x")

# Creating text explaining each sorting method
sortexplan = ttk.Label(base, foreground="blue", text=(Explan[1]+Explan[0]), font=("Arial", 14, "bold"), wraplength=600, justify="center")
sortexplan.pack(side="top", anchor="center", expand=True)

# Creating the instructions text
ttk.Label(base, text="Learn how quadratic sorting algorithms work by doing them! " \
"Click on one of the tiles above (including the hold tile) and then click another one to turn the second tile into the first." \
" Follow the description of the sorting algorithm above and sort the list in ascending order, then click next algorithm to try a different method.", font=("Arial", 12, "bold"), wraplength=600, justify="center").pack(side="top", anchor="center", expand=True, pady=10)

# Creating button 1
btnquit = ttk.Button(base, text="Quit", command=view.destroy)
btnquit.pack(side="top", anchor="center")

# Creating the quit button
btnnxt = ttk.Button(base, text="Try a Different Sorting Algorithm", command=lambda: switchsorting())
btnnxt.pack(side="top", anchor="center", pady=10)

# Starts the rendering loop which continuously updates and runs the command associated with each button when the button is pressed
view.mainloop()
