
#impoting turtle library
import turtle

#creating a first turtle as pen
pen = turtle.Turtle()
pen.speed(1700)           # specifying the speed of the pen
pen.width(2)              #specifying the width of the pen

#creating the screen
screen = turtle.Screen()
screen.bgcolor("black")          #colour of the screen
screen.title("4X4 Puzzle Game")  #title of the screen

#selecting the dimensions of the grid;
size = 400
cell = size//4

#taking the pen to starting point
pen.hideturtle()
pen.penup()
pen.goto(-200,200)

#definig the clour arrangment for the grid.
colours = [
    ["green", "cyan", "teal", "olive"],
    ["blue", "powder blue", "royal blue", "navy blue"],
    ["purple", "violet", "pink", "light pink"],
    ["red", "orange", "gold", "white"]
]

#creating a duplicate of the grid list, to use it to compare later
final =[
    ["green", "cyan", "teal", "olive"],
    ["blue", "powder blue", "royal blue", "navy blue"],
    ["purple", "violet", "pink", "light pink"],
    ["red", "orange", "gold", "white"]
] 

#asigning numbers to each colour in the grid.
tile_pair = { "green":"1", "cyan":"2", "teal":"3", "olive":"4",
              "blue":"5", "powder blue":"6",
              "royal blue":"7", "navy blue":"8",
              "purple":"9", "violet":"10", "pink":"11",
              "light pink":"12","red":"13",
              "orange":"14", "gold":"15", "white":"16"
}


#defing a function to make the grid
def grid(colors):
    for row in range(4):
        for col in range(4):
            colo = colors[row][col]                         #selecting the colour for tile
            pen.penup()                                     # lift pen so it doesn't draw while moving
            pen.color("black")                              # selecting the colour of the pen(borders of the grid)
            pen.goto(col * cell - 200, -row * cell + 200)   # position depends on row & column
            pen.pendown()                                   # puting the pen down
        
            pen.fillcolor(colo)    # set fill color
            pen.begin_fill()       # start filling
            for _ in range(4):     # draw 4 sides of square
                pen.forward(cell)  # move forward one side length
                pen.right(90)      # turn 90 degrees right
            pen.end_fill()         # fill the square with selected color
        
            pen.penup()                                                          #lifting the pen
            pen.goto(col * cell + 50 -200 -10, -row * cell - 50 +200 -10)        #going to the place in the tile wher number should br shown
            pen.color("white")                                                   #colour of the number
            pen.pendown()                                                        #puting the pen down
            pen.write(tile_pair[colo], font=("Arial", 20, "normal"))             #defining the font of the number
            


#taking the player's name
name = input("Your Player_name: ")
# creating a file to keep record of players if it doesn't exist
# else appending the info to the file 
try:
    file = open("names.txt", "x")
    file.write(f"{name}\n")
    file.close()
except FileExistsError:
    file = open("names.txt", "a")
    file.write(f"{name}\n")
    file.close()
    
    

# defining h variable, it's gonna be used in the condition for while loop
h = 0
# this loop will check if the shuffled grid is solvable or not
# it will keep shuffling untill the gird becomes solvable
"""
to check if the grid is solvable or not:
1. see what is the number of the row of the black tile from below, note if it is even or odd
2. now arrange all the numbers in a line and look for number of smaller number for each number ahead in the line
   that will be the number of inversions.
3. for the grid to be solvable-
   if the row is even, then the inversions should be odd.
   if the row is odd, then the inversions should be even.
"""
# making a solvable starting board
def arrange_start(color):
    global h
    h = 0
    while h==0:# suffling the grid
        import random
        for n in colours:
            random.shuffle(n)
            random.shuffle(colours)
    #Creating iterations for elements in colours
        for n in colours:
            for m in n:
                if m == "white":
                    ro = colours.index(n) #row of blank tile
                    co = n.index(m) #Column of blank tile
                    t = n.pop(co) # poping the blank tile
                    colours[3].insert(3, t) # inserting the blank tile in bottom row in 4th position
                    # the loop goes on for every element, to avoid the error after inserting the tile we use try and except
                    try:
                        d = colours[3].pop(4) # poping the previous tile that was in bottom right position
                    except IndexError:
                        break # breaking the loop in case of error
                    n.insert(co, d) # inserting the previous tile that was in bottom right position in the previous position of blank tile
                    break # breaking after done
        combin_list=[]
    # we will append the numbers in this list to count the inversions
    #Creating iterations for elements in colours
        for n in colours:
            for m in n:
                if m == "white":             # checking if the element is white, so that we can find its row from below
                    l = 4 - colours.index(n)
                else:
                    combin_list.append(tile_pair[m]) # else appending the number connected to that element in combin_list
        count = 0
    #defining count, to count the number of inversions
        for k in combin_list:  # iterations for numbers in combin_list
            for r in range( combin_list.index(k) + 1, len(combin_list)): # creating r for indexs of the elements ahead of k in the list
                if k > combin_list[r]: # comparing
                    count += 1 # adding the count 
        if l%2 == 0: # if the row of blank tile is even
            if count%2 == 0: # checking if the inversions is even
                h=0 #value of h stays the same if even
            else:
                h=1# value of h becomes 1 if odd and we exit from the loop
        else:
            if count%2 == 0: # checking if the inversions is even
                h=1 # value of h becomes 1 if even and we exit from the loop
            else:
                h=0 #value of h stays the same if odd

arrange_start(colours) # calling the function


#now, the solvable grid is formed.
# let's draw it using turtle
grid(colours)
pen.hideturtle()# hiding the pen


"""
now, we will check the difficulty level by manhattan distance of the elements in our grid and the final
we will take the position of an element (other than blank tile) in our grid and check the horizontal and vertical distance with that of final
we will do this with each element and sum of all the diatances will be our manhattan sum(M_sum)
if M_sum<15, the level is easy
if M_sum is between 15 and 30, the level is medium
if M_sum is greater than 30, the level is difficult
"""

def level_status(lis_final, lis_colours):# first assigning M_sum to 0
    M_sum = 0

#Creating iterations for each elements in our grid
    for n in lis_final:
        for m in n:
            if m != "white": #checking if it is the blank tile
                x1 = n.index(m) #horizontal position in our grid
                y1 = lis_final.index(n)#vertical position in our grid
            #creating iterations for each element in final
                for a in lis_colours:
                    for b in a:
                        if b == m: # picking out the element that is the same from our grid in final
                            x2 = a.index(b) # horizontal position in final
                            y2 = lis_colours.index(a)# vertical position in final
                            break # breaking the loop when we have the positions
                xf = abs(x2 - x1) # the horizontal distance
                yf = abs(y2 - y1) # the vertical distance
                M_sum += xf + yf # summing it up
# Comparing the sum and deciding the level
    if M_sum<15:
        level = "Easy"
    if M_sum>=15 and M_sum<=30:
        level = "Medium"
    if M_sum>30:
        level = "Difficult"
#Displaying the level on the screen
    pen.penup()
    pen.goto(-75, 230)
    pen.pendown()
    pen.write(f"Level: {level}", font=("Arial", 20, "normal"))
# Creating a file to note down the move and board state of the player at each move
file = open("checkpoint.txt", "w")
file.write("Player moves\n")
file.close()
    
level_status(final, colours) # calling the function

import time #importing time to calculate the time spent in the game

start_time = time.time() # defining the start point of the time

pencil = turtle.Turtle() # creating another turtle as pencil to display the moves
pencil.hideturtle()                           #hiding pencil
c = 0
def move_start():# assigning a variable c to count the moves
    c = 0
    pencil.speed(1700)                            #definig speed of pencil
    pencil.color("white")                         #definig the colour
    pencil.penup()                                #lifting pencil
    pencil.goto(-50, -250)                        # taking it to the place for display
    pencil.pendown()                              # putting it down
    pencil.write(f"Moves : {c}", font=("Arial", 20, "normal") ) # writing the text 

move_start() # calling the function

# defining a function for counting the moves and changing the displayed move
def counting():
    global c
    c += 1
    pencil.penup()                                              #lifting pencil
    pencil.goto(-50, -250)                                      # taking it to the place for display
    pencil.pendown()                                            # putting it down
    pencil.clear()                                              # removing the previous display
    pencil.write(f"Moves : {c}", font=("Arial", 20, "normal") ) # writing the new display

# defining a function to restart the game-
def restart():
    global c
    c = 0
    pen.clear()    # clearing the grid and level display
    pencil.clear() # clearing the move count display
    arrange_start(colours) # making the format of the grid
    grid(colours) #drawing the board
    move_start() #displaying moves
    level_status(final, colours) #displaying the difficulty level
  
# defining a function to exchange the blank tile with the upper tile
# it overdraw the blank tile like the upper tile and the paint the upper tile white
#then change the arrangement of colours in our list "colours"
def exc_up():
    pen.color("black") #choosing the pen colour black for the borders as black
    # finding the row and column of the blank tile
    # iterations for elements in colours
    for n in colours:
        for m in n:
            if m == "white": 
                ro = colours.index(n) #row of blank tile
                co = n.index(m) #Column of blank tile
                break # breaking the loop after finding the row and column
    #we can move the blank tile up if it is in top row
    if ro == 0:
        print("invalid move")
    else:
        # overdrawing the blank tile as the upper tile
        pen.penup()
        pen.goto(-200+co*100, 200-ro*100) # the location of top left corner of blank tile
        pen.pendown()
        paint = colours[ro - 1][co] #assigning the colour of the upper tile to "paint"
        pen.fillcolor(paint)        # set fill color
        pen.begin_fill()            # start filling
        for _ in range(4):          # draw 4 sides of square
            pen.forward(cell)       # move forward one side length
            pen.right(90)           # turn 90 degrees right
        pen.end_fill()              # end filling
        pen.color("white") # choosing the colour of pen for the number as white
        pen.penup()
        pen.goto( -200+co*100 + 40, 200-ro*100 - 60) #the location of the number so it appears in the center of tile
        pen.pendown()
        pen.write(tile_pair[paint], font=("Arial", 20, "normal")) # the number connected to the paint and its font
        pen.penup()
        # Now painting the upper tile white
        pen.goto(-200+co*100, 200-ro*100 +100) #location of upper left corner of upper tile
        pen.fillcolor("white") # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill() # end filling
        # changing the arrangement of colours in our list "colours"
        for j in colours: # iterations for rows in our list
            if colours.index(j)==ro-1:      # locating the row of the upper tile
                a = j.pop(co)               #poping the upper tile colour from its row
                colours[ro].insert(co, a)   #inserting the upper tile colour in the row below in the same coloumn
            elif colours.index(j)==ro:      # locating the row of the blank tile which has been shifted to the right while inserting the upper tille
                b = j.pop(co +1)            #poping the blank tile colour
                colours[ro-1].insert(co, b) # inserting it in the previous place of upper tile
                
 
# defining a function to exchange the blank tile with the lower tile
# it overdraw the blank tile like the lower tile and the paint the upper tile white
#then change the arrangement of colours in our list "colours"
def exc_down():
    pen.color("black")#choosing the pen colour black for the borders as black
    # finding the row and column of the blank tile
    # iterations for elements in colours
    for n in colours:
        for m in n:
            if m == "white":
                ro = colours.index(n) #row of blank tile
                co = n.index(m) #Column of blank tile
                break # breaking the loop after finding the row and column
    # we can't move the blank tile down if it is in the bottom row
    if ro == 3:
        print("invalid move")
    else:
        # overdrawing the blank tile as the lower tile
        pen.penup()
        pen.goto(-200+co*100, 200-ro*100) # the location of top left corner of blank tile
        pen.pendown()
        paint = colours[ro + 1][co] #assigning the colour of the lower tile to "paint"
        pen.fillcolor(paint)   # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         # end filling
        pen.color("white") # choosing the colour of pen for the number as white
        pen.penup()
        pen.goto( -200+co*100 + 40, 200-ro*100 - 60) #the location of the number so it appears in the center of tile
        pen.pendown()
        pen.write(tile_pair[paint], font=("Arial", 20, "normal")) # the number connected to the paint and its font
        # Now painting the lower tile white
        pen.penup()
        pen.goto(-200+co*100, 200-ro*100 - 100) #location of upper left corner of lower tile
        pen.fillcolor("white") # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         # end filling
        # changing the arrangement of colours in our list "colours"
        for t in colours: # iterations for rows in our list
            if colours.index(t)==ro:        #locating the row of blank tile
                h = t.pop(co)               # poping the blank tile
                colours[ro+1].insert(co, h) # inserting the blank tile in the lower row in the same colomn
            elif colours.index(t)==ro+1:    # locating the row of lower tile which has been shifted to the right while inserting the blank tile
                g = t.pop(co+1)             # poping the lower tile
                colours[ro].insert(co, g)   # inserting it in the previous place of blank tile
    
 
# defining a function to exchange the blank tile with the left tile
# it overdraw the blank tile like the left tile and the paint the upper tile white
#then change the arrangement of colours in our list "colours"
def exc_left():
    pen.color("black")#choosing the pen colour black for the borders as black
    # finding the row and column of the blank tile
    # iterations for elements in colours
    for n in colours:
        for m in n:
            if m == "white":
                ro = colours.index(n) #row of blank tile
                co = n.index(m) #Column of blank tile
                break # breaking the loop after finding the row and column
    # we can't move the blank tile left if it is in the leftmost column
    if co == 0:
            print("invalid move")
    else:
        # overdrawing the blank tile as the left tile
        pen.penup()
        pen.goto(-200+co*100, 200-ro*100) # the location of top left corner of blank tile
        pen.pendown()
        paint = colours[ro][co - 1] #assigning the colour of the left tile to "paint"
        pen.fillcolor(paint)   # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         # end filiing
        pen.color("white") # choosing the colour of pen for the number as white
        pen.penup()
        pen.goto( -200+co*100 + 40, 200-ro*100 - 60) #the location of the number so it appears in the center of tile
        pen.pendown()
        pen.write(tile_pair[paint], font=("Arial", 20, "normal")) # the number connected to the paint and its font
        # Now painting the left tile white
        pen.penup()
        pen.goto(-200+co*100 - 100, 200-ro*100) #location of upper left corner of left tile
        pen.fillcolor("white") # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         # end filling
        # changing the arrangement of colours in our list "colours"
        for s in colours: # iterations for rows in our list
             if colours.index(s) == ro:   #locating the row of blank tile
                for y in s:               # iterations for elements in the row
                    if s.index(y) == co:  #locating the blank tile
                        u = s.pop(co)     # poping the blank tile
                        s.insert(co-1, u) #inserting it in the place of left tile in the same row
                        


# defining a function to exchange the blank tile with the right tile
# it overdraw the blank tile like the right tile and the paint the upper tile white
#then change the arrangement of colours in our list "colours"
def exc_right():
    pen.color("black") #choosing the pen colour black for the borders as black
    # finding the row and column of the blank tile
    # iterations for elements in colours
    for n in colours:
        for m in n:
            if m == "white":
                ro = colours.index(n) #row of blank tile
                co = n.index(m) #Column of blank tile
                break # breaking the loop after finding the row and column
    # we can't move the blank tile right if it is in the rightmost column
    if co == 3:
            print("invalid move")
    else:
        # overdrawing the blank tile as the right tile
        pen.penup()
        pen.goto(-200+co*100, 200-ro*100) # the location of top left corner of blank tile
        pen.pendown()
        paint = colours[ro][co + 1] #assigning the colour of the right tile to "paint"
        pen.fillcolor(paint)   # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         #end filling
        pen.color("white") # choosing the colour of pen for the number as white
        pen.penup()
        pen.goto( -200+co*100 + 40, 200-ro*100 - 60) #the location of the number so it appears in the center of tile
        pen.pendown()
        pen.write(tile_pair[paint], font=("Arial", 20, "normal")) # the number connected to the paint and its font
        # Now painting the left tile white
        pen.penup()
        pen.goto(-200+co*100 + 100, 200-ro*100) #location of upper left corner of right tile
        pen.fillcolor("white") # set fill color
        pen.begin_fill()       # start filling
        for _ in range(4):     # draw 4 sides of square
            pen.forward(cell)  # move forward one side length
            pen.right(90)      # turn 90 degrees right
        pen.end_fill()         # end filling
        # changing the arrangement of colours in our list "colours"
        for s in colours: # iterations for rows in our list
            if colours.index(s) == ro:    #locating the row of blank tile
                for y in s:               # iterations for elements in the row
                    if s.index(y) == co:  #locating the blank tile
                        u = s.pop(co)     # poping the blank tile
                        s.insert(co+1, u) #inserting it in the place of right tile in the same row
                        
                        
# definig a funtion to create leaderboard of top 3 player on the basis of time taken
#lesser the time higher the rank
"""
this function appends each line from the files in a list and then takes out the minimun 3 times from the times list
and uploads the corresponding names into the leader's board file
this function will give file not found and value error when the first player is playing if we don't use try and except
"""
def measure(file1, file2):
    # making lists
    times = []
    times2 = []
    list_1 = []
    list_2 = []
    try:
        # appending time in the list
        with open(f"{file2}.txt", "r") as f:
            for line in f:
                times.append(line)
    except FileNotFoundError:
        pass
    try:
        #appending names in another list
        with open(f"{file1}.txt", "r") as f:
            for line in f:
                list_1.append(line)
    except FileNotFoundError:
        pass
    # taking minimum 3 time from the times list and appending into another list
    for v in range(0,3):
        try:
            times2.append(min(times))
            y = times.index(min(times))
            list_2.append(list_1[y])
            times.remove(min(times))
        except ValueError:
            pass
    # writing the last list into the leader'sboard file
    for n in list_2:
        try:
            file = open("leader'sboard.txt", "x")
            file.write(f"{n}\n")
            file.close()
        except FileExistsError:
            file = open("leader'sboard.txt", "a")
            file.write(f"{n}\n")
            file.close()
        
        

# definig a function to compare the board state to the final
#if true, then implementing the following
# 1. calculating the time spent in minutes and seconds
# 2. clearing the screen and displaying u won, moves and time spent
# 3. noting down the record of this player in a file
def check_win():
    if colours == final: #Comparing the board
        end_time = time.time()                    #recording the end time
        measure_time = int(end_time - start_time) #calculating the time spent
        mins = measure_time//60                   # calculating minutes
        seconds = measure_time%60                 # calculating seconds
        pen.clear()    # clearing the grid and level display
        pencil.clear() # clearing the move count display
        pencil.penup()       # lifting the pencil
        pencil.goto(-175, 0) # going to location for displayimg u won
        pencil.pendown()     # putiing the pencil down
        pencil.write("Congratulations! You Won!", font=("Arial", 20, "normal")) # writting the text
        pencil.penup()         # lifting the pencil
        pencil.goto(-175, -30) # going to location for displaying moves
        pencil.pendown()       # putiing the pencil down
        pencil.write(f"Moves: {c}", font=("Arial", 20, "normal")) # writting the text
        pencil.penup()         # lifting the pencil
        pencil.goto(-175, -60) # going to location for displaying time
        pencil.pendown()       # putiing the pencil down
        pencil.write(f"Time spent: {mins}:{seconds}", font=("Arial", 20, "normal")) # writting the text
        # wriring time taken in a file by each player
        try:
            file = open("time spent.txt", "x")
            file.write(f"{measure_time}\n")
            file.close()
        except FileExistsError:
            file = open("time spent.txt", "a")
            file.write(f"{measure_time}\n")
            file.close()
        try:
            file = open("moves.txt", "x")
            file.write(f"{c}\n")
            file.close()
        except FileExistsError:
            file = open("moves.txt", "a")
            file.write(f"{c}\n")
            file.close()
        measure("names", "time spent")
        measure("moves","time sepent")
        measure("time spent", "time spent")# updating leader'sbooard
"""
the moves in this puzzle will be made using arrow keys.
"""
# defing a function for the actions to be taken when up arrow key is pressed
def exchange_up_count():
    exc_up()   # function for moving the blank tile up
    counting() # function for counting and displaying moves
    check_win()# fuction to check the board state
    # appending the move number, direction and board state in a file
    file = open("checkpoint.txt", "a") 
    file.write(f"Move count = {c}\n")
    file.write("Move direction = up\n")
    file.write(f"{str(colours)}\n")
    file.close()

# defing a function for the actions to be taken when down arrow key is pressed
def exchange_down_count():
    exc_down() # function for moving the blank tile down
    counting() # function for counting and displaying moves
    check_win()# fuction to check the board state
    # appending the move number, direction and board state in a file
    file = open("checkpoint.txt", "a")
    file.write(f"Move count = {c}\n")
    file.write("Move direction = down\n")
    file.write(f"{str(colours)}\n")
    file.close()

# defing a function for the actions to be taken when left arrow key is pressed
def exchange_left_count():
    exc_left() # function for moving the blank tile left
    counting() # function for counting and displaying moves
    check_win()# fuction to check the board state
    # appending the move number, direction and board state in a file
    file = open("checkpoint.txt", "a")
    file.write(f"Move count = {c}\n")
    file.write("Move direction = left\n")
    file.write(f"{str(colours)}\n")
    file.close()

# defing a function for the actions to be taken when left arrow key is pressed
def exchange_right_count():
    exc_right()# function for moving the blank tile right
    counting() # function for counting and displaying moves
    check_win()# fuction to check the board state
    # appending the move number, direction and board state in a file
    file = open("checkpoint.txt", "a")
    file.write(f"Move count = {c}\n")
    file.write("Move direction = right\n")
    file.write(f"{str(colours)}\n")
    file.close()


# assigning functions to their respective arrow keys
screen.listen()
screen.onkey(exchange_up_count, "Up")
screen.onkey(exchange_down_count, "Down")
screen.onkey(exchange_left_count, "Left")
screen.onkey(exchange_right_count, "Right")
screen.onkey(restart, "a")

        

        
        





        
