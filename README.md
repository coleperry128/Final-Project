# Final-Project
An interactive visualization of sorting algorithms studied in CISC 121

Demo Video Link: https://www.kapwing.com/w/Ma45mt0doE

<strong>Description: </strong>

This program is a visual and interactive demonstration of 3 of the sorting algorithms covered in CISC 121. The user is given the description of a sorting algorithm (bubble, insertion and selection) and follows the instructions to sort a randomly generated list. The sorting is done by clicking on a widget in the list or the holder tile and then another tile which changes the value of the second tile to that of the first one. This is designed to emulate the way a computer sorts a list.

The program includes a quit button, a button to reset the list, text describing sorting methods, instructions, a button which changes the list to a new unsorted random list and changes which sorting algorithm instructions are displayed, and a message displayed when the list is successfully sorted.

The only modules used in this application are Tkinter, random and copy, all of which are included in standard python.


<strong>Lessons Learned: </strong>

I learnt a lot about how the Tkinter module worked and overcame some challenges in its implementation. The use of the mainloop() function which automatically updates the graphics and executes button widgets when activated was difficult to implement but made the program much more time efficient. This also challenged me to manage global vs local variables in a way which is usually not needed. Overall, the length and complexity of the program provided the greatest challenge.

<strong>Opportunities: </strong>

In the future, I would like to make similar programs with UI, but make them more efficient. For example, the use of many if statements to define the swap feature for changing the values on tiles as a set of code for pressing each individual button is inefficient. If I could instead make one function which applies efficiently to all button actions it would decrease code complexity greatly. Similar programs could also be applied to other sorting methods, and the program could also be extended with animation (such as the tiles moving rather than simply changing value).

<strong>Wins: </strong>

I am most proud of how I could learn to use the Tkinter module and apply it to the problem. This was not covered in class and UI was covered very little in general. I applied the module and used many different widgets and functions to achieve my goal.

<strong>Citations: </strong>

Python Software Foundation. (2019). Tkinter — Python interface to TCL/TK — Python 3.7.2 documentation. Python.Org. https://docs.python.org/3/library/tkinter.html
