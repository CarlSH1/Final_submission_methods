#Exercises 1-8
##By Studygroup 10; Carl (CR), Maria (MM), Victoria (VI) and Mia (MT)
##Assignment 02 consists of our completed Exercises 1–8 from the Python / PsychoPy workshop

#MT
#Exercise 1 - Variables and data types

#MT
##Part 1: Your first variable
#1.	Make a variable of any type, with a comment above it describing it
#2.	Print its value to the console
#3.	Print its type to the console

#MT
#Defining my mom’s name:
mom = "Karina"
print(mom)
print(type(mom)) #It is a string

#MT
##Part 2: Strings
#1.	Print the string "Null hypothesis: Eating ice cream does not improve mood"
#2.	Store it in a variable called null_hypothesis
#3.	Print the first four characters of null_hypothesis
#4.	Print the last four characters.

print("Null hypothesis: Eating ice cream does not improve mood")
null_hypothesis = "Null hypothesis: Eating ice cream does not improve mood"
print(null_hypothesis[0:4]) #"Null"
print(null_hypothesis[-4:]) #"mood"

#MT
##Part 3: String methods
#split null_hypothesis by spaces and store the output in a variable called split_var
split_var = null_hypothesis.split()

#MT
#Print split_var[1]. What is the output? What is the function of the square brackets, and of the index inside them?
print(split_var[1])            #"hypothesis:" #The function of the brackets is to print the second element of split_var
print(split_var[1][1])         #"y" #Prints the second character of the second element

#MT
#Split null_hypothesis by the colon (:) character and store the output in a new variable
split_null = null_hypothesis.split(":")
print(split_null)

#MT
#Index the word 'hypothesis' out of split_var and store it in a variable called hypothesis_word. Look closely at what you get
hypothesis_word = split_var[1]
print(hypothesis_word) # 'hypothesis:' (colon included), as I index by the whole second element

#MT
#Convert hypothesis_word to upper case and store it in hypothesis_word_upper
hypothesis_word_upper = hypothesis_word.upper()
print(hypothesis_word_upper) # 'HYPOTHESIS:'

#MT
#Use .replace() to replace the word hypothesis in null_hypothesis with hypothesis_word_upper
null_hypothesis = null_hypothesis.replace("hypothesis", hypothesis_word_upper)
print(null_hypothesis)

#MT
#Test whether hypothesis_word_upper starts with "H"
print(hypothesis_word_upper[0]=="H") # True

#MT
#Get the length of null_hypothesis.
print(len(null_hypothesis)) # 55

#MT
##Part 4: Numbers
#Make an integer variable and a floating-point variable
integer = 1
floating_point = 1.5

#MT
#Print the types of both.
type(integer), type(floating_point)

#MT
#Add them. What type is the result?
integer+floating_point, type(integer+floating_point) #it turns into a floating point

#MT
#Subtract them. What happens?
integer-floating_point, type(integer-floating_point) #When working with floating points, it the resulat is always a floating point

#MT 
#Divide them.
integer/floating_point, type(integer/floating_point)

#MT
#Multiply them and store the output in a new variable.
product = integer*floating_point
type(product)

#MT
##Part 5: f-strings
#Imagine printing information about the current subject on an experiment screen. The subject differs in each experiment, and so does their reaction time
#Make a variable with a subject ID and one with a reaction time
subject_id = 1
reaction_time = 1.4567

#MT
#Print an expression that says The current subject is followed by the subject’s ID, using an f-string
print(f"The current subject is {subject_id}")

#MT
#Print an expression that says The current subject is [ID] and their reaction time is [RT], both values inserted from your variables. Bonus: show the reaction time with exactly 2 decimals
print(f"The current subject is {subject_id} and their reaction time is {reaction_time:.2f}")

#MT
#BONUS
##Build the full sentence in one go: using only split_var, .upper() and an f-string, print We failed to reject the NULL HYPOTHESIS., without typing the words “null” or “hypothesis” yourself
print(f"We failed to reject the {split_var[0].upper()} {split_var[1][:-1].upper()}.")	#here [:-1] removes the final :.

#MM
#Excercise 2 - Lists
##Part1: Defining lists
# Make variables containing 10-items lists, one of each:
# 1. All string items
# 2. All integer items
# 3. All floating-points items
# 4. Mixed strings, integers and floats

names= ["Oto","Eva", "Ema", "Iva", "Mia", "Teo", "Milo", "Maja", "Jano", "Dano"]
integers= [1,2,3,4,5,6,7,8,9,10]
floats= [1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5]
mixed= ["Milo", 1, 2.5, "Iva", 3, 4.5, "Teo", 5, 6.5, "Ema"]

combined= [names, integers, floats] #a list that holds three other lists
print(combined)

#MM
##Part2: Indexing lists
# 1.  Return the 4th item of each of lists 1-3
# 2. Return the first item of combined
# 3. Now figure out how to index the first word only from combined
 
print(names[3])
print(integers[3])
print(floats[3])

print(combined[0]) #the first thing inside combined, which is the whole names list
#We do not get just one word, we get the whole names list
#because the items of combined are lists, not words
print(combined[0][0]) #first pick the names list then the first item inside it

#MM
##Part3: Changing list items
# 1. Replace an item in one of your lists with another, using indexing
# 2. Append an item to the end of one of your lists
# 3. Insert a new item between two existing items
#4. Replace the first item of combined with a new item, then print combined

names[0]= "Olaf"
names.append("Miro")
names.insert(1, "Ela")

print(names)

combined[0]= "gone"
print(combined) #The entire first list was replaced by one string,
#the other two lists stayed the same

#MT
#Excercise 3 - Loops

#MT
##Part 1: Basic for loops
#Make a list where each item is one of the five basic senses (hearing, seeing, etc.) as a character string. Then use a for loop to iterate over all 5 senses and print their names
#Use a formatted string expression to print: “One of the five human senses is {sense}” on each iteration of the loop (where sense is updated on each iteration of the loop).

senses = ["seeing", "feeling", "tasting", "smelling", "hearing"]	

for sense in senses:
    print(f"One of the five human senses is {sense}")

#MT
##Part 2: Using counter variables in for loops
#1.	Define a counter variable sense_number
#2.	Rewrite the for loop from Part 1, but add 1 to sense_number on each iteration of the loop.
#3.	Add a print expression to the loop that prints a sentence containing the value of sense_number and sense on each iteration.

senses = ["seeing", "feeling", "tasting", "smelling", "hearing"]
sense_number = 1 # sense number is a numeric because it is an numeric

for sense in senses:
    print(f"One of the five human senses is number {sense_number}: {sense}")  
    sense_number += 1

#MT
##Part 3: For loops by list indexing
#1.	Make a new list variable numeric_order, this time containing the words “first”, “second”, “third”, “fourth”, etc. through “tenth”. So, there should be 10 items in this list.
#2.	Write code to return the total number of items in numeric_order and store this value in a variable called len_order.
#3.	Use range() to generate a range of values from 0 up to but not including len_order. Store this range of values in a variable called order_range
#4.	Write a for loop that iterates over order_range, indexes each item of numeric_order using the current iteration number and prints it.

numeric_order = [ "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]

len_order = len(numeric_order)
order_range = range(len_order)

for number in order_range:
    print(numeric_order[number])

#MT
##Part 4: While loops
#1.	Create a counter variable that is initialized with a value of 0.
#2.	Write a loop that iteratively increases the counter by 2 while the counter is less than 30.
#3.	On each iteration of the loop print “I am current age, not yet 30”, where current_age is the value of the counter.

current_age = 0

while current_age < 30:
    print(f"I am {current_age}, not yet 30")
    current_age += 2

#MT
##BONUS - Nested for loop
#1.	Make a list of fruits.
#2.	Iterate over this list in a for loop.
#3.	Make a for loop inside of this outer loop that iterates over each character in the current item and prints it separately!

fruits = ["kiwi", "banana", "pineapple", "peach", "apple"]

for fruit in fruits:
    for character in fruit:
        print(character)

#MM
#Exercise 4 - Functions & Modules

##Part1: Write your own simple function
#Write a function that prints the expression this is my first function!,  then call the function.  

def first_function():
    print("This is my first function!")
first_function()

#MM
##Part2: Inputs & relational operators
# 1. Redefine the function with an input argument name
# 2. Inside the function, evaluate whether the name is 'anna'
# 3. If it is, print may be your teacher else print is not your teacher
# 4. Call the function from the console, first passing your own name
# 5. Then pass the name 'anna'
# 6. What does your function print on each call?
   
def first_function(name): 
    if name == "anna":
        print("May be your teacher.")
    else:
        print("Is not your teacher.")

first_function("maria") #Prints is not your teacher, any name except anna
first_function("anna") #Prints may be your teacher
#For my own name it prints it is not your teacher

#MM
##Part3:  Outputs & relational/logical operators
# Now redefine the function, this time with an output:
#  1. Inside the function, define a variable called teacher with the value True if the input name is 'anna',  otherwise False
# 2. Return this variable from the function
# 3. Call the function with 'anna' as input and store the returned value in a variable in the console
# 4. Print that variable. What is it? And could you have gotten teacher from the console without the return?

def first_function(name):
    if name == "anna": # Check whether the name is 'anna'
        print("May be your teacher.")
        teacher = True
    else:
        print("Is not your teacher.")
        teacher = False

    return teacher # Hand the True/False value back to the caller

func_output = first_function("anna") #The returned value is stored in a variable
print(func_output) #It is true

#Without return, no, because variables created inside a function only exist inside it
#With return we keep the value so it can be stored in a variable and used later

#MM
##Part4:  Store your function in a module
# 1. Make a new .py file in the same folder as your exercise file. Name it my_module.py
# 2. Copy your function from Part 3 into it and save
# 3. In your exercise file, import the module with import my_module
# 4. Call the function with my_module.first_function('anna') and store the returned value
# 5. Print the returned value. Does it work?

#MM
def first_function(name):
    if name == "anna":
        print("May be your teacher.")
        teacher = True
    else:
        print("Is not your teacher.")
        teacher = False

    return teacher

import my_module
result= my_module.first_function("anna")
print(result)
#Yes, the function is stored in my_module
#and after importing we can use it in its file

#MM
def word_lengths(text):
    words = text.split() #Splits the sentemce into  a list of words
    lengths = []
    for word in words:
        lengths.append(len(word))  #Counts the letters in each word
    return lengths #Returns the counts as a list

def check_limit(week):
    limit= 2.5
    day= 0
    days_reached= 0
    while day< len(week):  #While loop goes through the days one by one
        hours= week[day]
        if hours < 0 or hours > 24:  #For each day it checks if the number is valid, between 0-24 hours
            print("Day", day+ 1, "- not a valid number")
        else:
            if hours >= limit:  #and if the screen time is at or above the daily limit
                print("Day", day + 1, "- limit reached")  #It prints limit reached or okay for each day
                days_reached= days_reached + 1
            else:
                 print("Day", day + 1, "- okay")
            day = day + 1
    return days_reached #It returns on how many days was the limit reached

#MM
##Part5:  Get creative
# 1. Variable types
# 2. Lists & loops (for loops, while loops)
# 3.  Logical / relational operations
# 4.  Function inputs & outputs 
# 5.  Modules  
#I wrote 2 functions and stored them into my_module.py
#word_lengths, counts the letters in each word of a sentence
#check_limit, checks a week of screen time against a daily limit of 2.5 hours

#MM
import my_module

result= my_module.word_lengths("My screen time was way too high today")

print(result) #List with the letter count of each word

my_week= [3.0, 2.0, 2.5, 1.5,4.0, 2.0, 1.0] #Hours of screen time for 7 days
result= my_module.check_limit(my_week)

print("Limit reached on", result, "days")

#VI
#Exercises - The PsychoPy Playground

#VI
##Part 1
from psychopy import visual, event, core

win = visual.Window(size=(1280, 720), fullscr=False,
                    color='blue', checkTiming=False)
win.flip()    
core.wait(2)
win.close()
core.quit()

#VI
##Part 2
from psychopy import visual, event, core

win = visual.Window(size=(1280, 720), fullscr=False,
                    color='blue', checkTiming=False)

Var1 = visual.TextStim(win, text="Victoria", height=0.05, color='white')
Var1.color = 'yellow'
Var1.draw()
win.flip()
core.wait(2)

win.close()
core.quit()

#VI
##Part 3
from psychopy import visual, event, core
win = visual.Window(size=(1280, 720), fullscr=False,
                    color='blue', checkTiming=False)
Var1 = visual.TextStim(win, text="Victoria", height=0.05, color='white', pos=(0, 0.7))
Var1.color = 'yellow'
Var1.draw()

img=visual.ImageStim(win, image='rabbit.jpg')
img.draw()
win.flip()
event.waitKeys()

win.close()
core.quit()

#VI
##Part 4
from psychopy import visual, event, core
win = visual.Window(size=(1280, 720), fullscr=False,
                    color='blue', checkTiming=False)
Var1 = visual.TextStim(win, text="Victoria", height=0.05, color='white', pos=(0, 0.7))
Var1.color = 'yellow'
Var1.draw()
win.flip()
core.wait(2)

img=visual.ImageStim(win, image='rabbit.jpg')
label = visual.TextStim(win, text='My rabbit', color='white',
                        height=0.08, pos=(0, 0.7))
img.draw()
label.draw()
win.flip()
event.waitKeys()

win.close()
core.quit()

#MM
#Exercise - The fleeing rabbit

#MM
##Step1
#Setup: collect and shuffle
from psychopy import visual, event, core
import glob
import random

images = glob.glob('stimuli/stimulus*.jpg') #Collect all scene images from the stimuli folder
random.shuffle(images)
print(images)

#MM
##Step2
#The window
win = visual.Window(size=(1280, 720), fullscr=False,
                    color='black', checkTiming=False)

#MM
##Step3
#Functions
def msg(text):
    message = visual.TextStim(win, text= text, height=0.06)
    message.draw()
    win.flip()
    event.waitKeys() #Wait until any key is pressed

def show_stim(image):
    stim = visual.ImageStim(win, image=image)
    stim.draw()
    win.flip()

#MM
#Welcome screen
msg('The Fleeing Rabbit\n\n'
    'In this task you will see scenes with either a lion or a burrow.\n\n'
    'If you see a LION, press the OPPOSITE arrow.\n\n'
    'If you see a BURROW, press the arrow key on its SAME side.\n\n'
    'Press any key to start.')

#MM
##Step4
#Trial loop
for image in images:
    show_stim(image)

#MM
##Step5
#Collect the response
    keys = event.waitKeys(keyList=['left', 'right']) #Only the arrow keys count
    key = keys[0]

#MM
##Step6
#Derive the correct key
    if image.endswith('L.jpg'): #The end of the filename tells us the correct answer
        correct_key = 'left'
    else:
        correct_key = 'right'

#MM
##Step7
#Feedback
    if key == correct_key: #Compare the pressed key with the correct one
        show_stim('stimuli/success.jpg')
    else:
        show_stim('stimuli/failure.jpg')
    core.wait(2) # Keep the feedback on screen for 2 seconds
   
#MM
#Goodbye message
msg('That was it. Thank you! Press any key to close.')

win.close()
core.quit()

#CR
#Exercise 6 - Weigh Your Own Decisions

#CR
#Part 1
from psychopy import visual, event, core
import random

win = visual.Window(size=(1280, 720), fullscr=False,
                    color='black', checkTiming=False)
stopwatch = core.Clock()
pic = visual.ImageStim(win, image='rabbit.jpg', size=0.5)

waits = [1, 1.5, 2, 2.5, 3]
random.shuffle(waits)

for wait in waits:
    win.flip()            
    core.wait(wait)

    pic.draw()            
    win.flip()            
    stopwatch.reset()

    event.waitKeys()
    rt = stopwatch.getTime()
    print(f'Simple reaction: {rt:.3f} seconds')

win.close()
core.quit()

#CR
#Part 2
from psychopy import visual, event, core
import random

win = visual.Window(size=(1280, 720), fullscr=False,
                    color='black', checkTiming=False)

stopwatch = core.Clock()

#CR
#When the rabbit appears
waits = [1, 1.5, 2, 2.5, 3]
random.shuffle(waits)

win.flip()       
core.wait(waits[0])

#CR
# Where the rabbit appears
positions = [(-0.5, 0), (0.5, 0)]
random.shuffle(positions)

pic = visual.ImageStim(win, image='rabbit.jpg', size=0.5)
pic.pos = positions[0]
pic.draw()
win.flip()      
stopwatch.reset()

keys = event.waitKeys(keyList=['left', 'right'])
rt = stopwatch.getTime()
key = keys[0]

#CR
#was it the right key
if pic.pos[0] < 0:                  
    correct_key = 'left'
else:
    correct_key = 'right'

print(f'Choice reaction: {rt:.3f} s, pressed {key}, correct was {correct_key}')

win.close()
core.quit()

#CR
#Part 3-5
# Set up
import glob
import random
images = glob.glob('stimuli/stimulus*.jpg')
random.shuffle(images)

#CR
# Count correct and incorrect reponses
correct = 0
incorrect = 0

from psychopy import visual, event, core

win = visual.Window(
    size=(1080, 720),     
    color='black',        
    fullscr=False,        
    checkTiming=False)    

stopwatch = core.Clock()

#CR
# Create lists (to calculate response times)
rts = []
lion_rts = []
burrow_rts = []

#CR
# Functions
def msg(text):
    message = visual.TextStim(win, text=text, height=0.08)
    message.draw()
    win.flip()
    event.waitKeys()
    
def show_stim(image):
   img = visual.ImageStim(win, image=image)
   img.draw()
   win.flip()
 
 # Initial messages 
msg("Welcome to the experiment! Press any key for instructions.")
msg("Flee from the lion if it shows. Run to the burrow if it shows. Use the arrows to choose. Press any key to begin..")

#CR
# Trial loop
for image in images:
    show_stim(image)
    stopwatch.reset()
    
    keys = event.waitKeys(keyList=['left', 'right'])
    rt = stopwatch.getTime()
    key = keys[0]
    rts.append(rt)
    
        
    if image.endswith('_L.jpg'):
        correct_key = 'left'
    else:
        correct_key = 'right'
        
    if key == correct_key: 
        feedback = visual.ImageStim(win, image='stimuli/success.jpg')
        correct += 1

    else: 
        feedback = visual.ImageStim(win, image='stimuli/failure.jpg')
        incorrect += 1
        
    # Rename files with 'lion' and 'burrow' to calculate seperate average reaction times. 
    if 'lion' in image:
        trial_type = 'lion'
    else:
        trial_type = 'burrow'
        
    if key == correct_key: 
        if trial_type == 'lion':
            lion_rts.append(rt)
        else:
            burrow_rts.append(rt)
        
    feedback.draw()
    win.flip()
    core.wait(2)
    
    # Print information and response time
    print(f'{image}: {key} pressed, correct was {correct_key}, rt {rt:.2f} s')
    
#CR  
# Final message and calculation of reponse times
msg(f'Congratulations\n\n Correct {correct} \n\n Incorrect {incorrect}')
msg(f'Average reaction time: {sum(rts) / len(rts):.2f} seconds. Press any key to continue!')
msg(f'Burrow trials: {sum(burrow_rts) / len(burrow_rts):.2f} seconds on average.\n'
    f'Lion trials: {sum(lion_rts) / len(lion_rts):.2f} seconds on average.\n\n'
    'Press any key to close.')
    
win.close()
core.quit()


#Exercise 7

#MT
from psychopy import visual, event, core, gui, data

import glob
import random
import os
import pandas as pd

#MT
#Creating a dialog box
box = gui.Dlg(title='The Fleeing Rabbit')
box.addField('Native language')
box.addField('Handedness', choices=['Right-handed', 'Left-handed'])
box.show()

if box.OK:
    print(box.data)
    language = box.data[0]
    handedness = box.data[1]
else:
    core.quit()

#MT
#Creating anonymous participant ID
participant_id = f'P{random.randint(10000, 99999)}'

#VI
#The set up
images = glob.glob('stimuli/stimulus*.jpg')
random.shuffle(images)
stopwatch = core.Clock()

#VI
#Set up of logfile to collect data
os.makedirs('logfiles', exist_ok=True)

date = data.getDateStr()
logfile_name = f'logfiles/logfile_{participant_id}_{date}.csv'

rows = []

#VI
#The window
win = visual.Window(size=(1080, 720), color='black',
                    fullscr=False, checkTiming=False)


#MT
#Function for displaying messages
def msg(text_in, color_in, height_in, pos_in):
    text = visual.TextStim(
        win,
        text=text_in,
        color=color_in,
        height=height_in,
        pos=pos_in)
    text.draw()

#MT
#Welcome message
msg('WELCOME', 'pink', 0.3, (0, 0.65))
msg('Use the left and right arrow keys to help the rabbit escape the lion and reach the safe hut!', 'white', 0.05, (0, -0.2))
msg('Press any key to enter', 'red', 0.05, (0, -0.6))

win.flip()
event.waitKeys()

#MT
#Counter variable and trial counter variable 
counter = 0
trial = 0

#MT
#Function for showing an image 
def show_stim(image):
    global counter

    img = visual.ImageStim(win, image=image)
    img.draw()
    win.flip()

    stopwatch.reset()  # Start reaction time

    keys = event.waitKeys(keyList=['left', 'right', 'escape'])
    key = keys[0]

    #Allowing the participant to quit using the escape button, but still saving the prior trials
    if key == 'escape':
        pd.DataFrame(rows).to_csv(logfile_name, index=False)
        win.close()
        core.quit()

    rt = stopwatch.getTime()

    #Determining the correct key
    if image.endswith('_L.jpg'):
        correct_key = 'left'
    else:
        correct_key = 'right'

    #Feedback
    if key == correct_key:
        accuracy = 1
        counter += 1
        feedback = visual.ImageStim(win, image='stimuli/success.jpg')
    else:
        accuracy = 0
        feedback = visual.ImageStim(win, image='stimuli/failure.jpg')

    feedback.draw()
    win.flip()
    core.wait(1)

    #Saving the trial information by appending the dictionary to a list
    rows.append({'trial': trial,
        'id': participant_id,
        'language': language,
        'handedness': handedness,
        'stimulus': image,
        'key': key,
        'correct_key': correct_key,
        'accuracy': accuracy,
        'rt': rt})

#VI
#The trial loop
for image in images:
    trial += 1
    show_stim(image)

#VI
#Save the data to a CSV file
logfile = pd.DataFrame(rows)
logfile.to_csv(logfile_name, index=False)

#VI
#The goodbye message
msg('That was it - thank you!', 'white', 0.1, (0, 0.5))
msg(f'You got {counter} correct!', 'white', 0.1, (0, 0.2))
msg('Press any key to close.', 'white', 0.07, (0, -0.2))

win.flip()
event.waitKeys()

win.close()
core.quit()

#MT
#Exercise 8 - Own self-paced reading experiment (Mia & Carl)

from psychopy import visual, event, core, gui, data
import random
import os
import pandas as pd

#MT
##Consent box:

#MT
#Consent form using the concent form template form Brightspace
consent_text = """
PARTICIPANT INFORMATION AND CONSENT FORM

Title: Reading and Word Recognition

You are invited to participate in a small research study conducted as part of a university
workshop exercise in Cognitive Science at Aarhus University. Please read the following information
before deciding whether to participate. If you have any questions, you can contact the researcher
using the contact information below:

Mia Tipsmark Klüver-Kristensen - au827264@uni.au.dk

Purpose
The purpose of this study is to investigate reading processes when people read a short story
presented one word at a time. The study is conducted as part of a university workshop exercise.

Procedure
If you agree to participate, you will read a short story presented one word at a time 
on a computer screen. You will press the space bar to display the next word. Your reaction 
times will be recorded. The task is expected to take approximately 5 minutes. 
Participation is voluntary. You may stop participating at any time without giving a 
reason or experiencing any negative consequences.

Data handling
Your age, native language, responses and reaction times will be recorded. Your data will 
be labelled with a randomly generated participant ID rather than your name. Data will be
used for this university workshop exercise.

Participation is voluntary. You may stop participating at any time during the experiment 
without giving a reason or experiencing any negative consequences.  As the data are stored 
under a randomly generated participant ID that is not provided to you, it may not be 
possible to identify and remove your individual data after the experiment has been completed.

Consent
By selecting OK, you confirm that you have read and understood this information and consent 
to participate. You may stop participating at any time without any negative consequences.
"""

#MT
#Creating a consent dialogue:
consent = gui.Dlg(
    title='Study Information',
    labelButtonOK='OK',
    labelButtonCancel='Cancel') 

#MT
#Adding the text and show the box:
consent.addText(consent_text)
consent.show()

#MT
#Quit the experiment if participant withdraws consent: 
if not consent.OK:
    core.quit()

#MT
#A list to collect the results is made:
results = []

#MT
##Dialog box
box = gui.Dlg(title='Self-paced reading test')
box.addField('Native language')
box.addField('Age')
box.show()

if box.OK:
    language = box.data[0]
    age = box.data[1]
else:
    core.quit()

#MT
##Participant id
participant_id = f'P{random.randint(10000, 99999)}'

#MT
#Creating a folder for the results:
os.makedirs('logfiles self-paced reading', exist_ok=True)
logfile_name = f'logfiles self-paced reading/{participant_id}_results.csv'

#MT
##Congurent story:
story = """One Thursday afternoon, 40 CogSci students from Aarhus packed up their bags and took a bus to a small cabin in Jutland. The goal was simple: escape lectures, assignments, and constant debates about how the brain works.
After settling in, a few students walked toward the nearby town to buy snacks. Along the way, they heard music blasting from a large barn and noticed a sign for a wedding celebration. Curious, they decided to check it out.
When they stepped inside, they were greeted by guests wearing medieval gear, green outfits, and donkey ears, with a huge picture of Shrek and Fiona decorating the wall. The bride and groom had organized a Shrek-themed wedding, complete with swamp decorations and an enormous onion-shaped wedding cake.
Before they could leave unnoticed, the groom spotted their confused faces and invited them to join. Soon, one student was wearing a donkey suit while another helped lead the wedding dance. By midnight, everyone was dancing next to the newlyweds, wondering if cognitive science could ever explain what had just happened."""

#MT
##Making a control condition of the unaltered story; a list where each item is a word from the story
control_cond = story.split() 

#MT
##Making the surprise condition and changing usual word to surprising word
surprise_cond = control_cond.copy() 

control_target = 'cake.'
surprise_target = 'brick.'

#MT
#Geting the index to target word in control story and replacing:
target_i = control_cond.index(control_target)
surprise_cond[target_i] = surprise_target

#CR
##Shuffle conidtion to a random participant/trail
conditions = ['control', 'surprise']
random.shuffle(conditions)

condition = conditions[0]

if condition == 'control':
    story_words = control_cond
else:
    story_words = surprise_cond

#MT
#Window
win = visual.Window(
    size=(1000, 700), units='pix', color='black', fullscr=False)

text = visual.TextStim(win, text='+', color='pink', height=48, units='pix')

#MT
#Text function
def show(message):
    text.text = message
    text.draw()
    win.flip()

#MT
#Creating a clock to measure reaction time:
clock = core.Clock()
event.clearEvents() #Clear key press events (just in case)

#CR
##Instructions:
show('You will read a story, presented one word at a time.\n'
     'Press Space to see the next word.\n'
     'Press Escape if you wish to stop the experiment.\n\n'
     'Press any key when you are ready to begin.')

event.waitKeys() #Wait for keypress
show('+') 
core.wait(0.8) #Show fixation cross fro only 0.8 seconds

#CR
#Present each word of the story and record how long the participant takes to press space:
for word_index in range(len(story_words)):
    
    #Clear earlier keypress events
    event.clearEvents()
    
    text.text = story_words[word_index]
    text.draw()

    #Resetting the clock when the window is flipped and the word appears (to get the best/most precise time-measure)
    win.callOnFlip(clock.reset)
    win.flip()

    #Record keypresses (either space or escape)
    keys = event.waitKeys(
        keyList=['space', 'escape'],
        timeStamped=clock)

    #Store keys (which contains key pressed and response time) in two variables: key & reaction_time. 
    key, reaction_time = keys[0]

     #Allowing the participant to quit using the escape button, but still saving the prior trials:
    if key == 'escape':
        pd.DataFrame(results).to_csv(logfile_name, index=False)
        win.close()
        core.quit()

#CR       
#Save the data from the current trial in the results list:
    results.append({
        'participant': participant_id,
        'language': language,
        'age': age,
        'condition': condition,
        'word_index': word_index,
        'word': story_words[word_index],
        'is_surprising': int(condition == 'surprise' and word_index == target_i),
        'rt_ms': reaction_time * 1000})

#CR
#Save the results in the logfiles folder made in the beggining
df = pd.DataFrame(results)
df.to_csv(logfile_name, index=False)

#CR
#Closing of with a goodbye-screen
show('Thank you for participating!\nWe appriciate your time.\n\nPress any key to finish.')

#CR
#Wait for the participant to press a key and close
event.waitKeys()
win.close()
core.quit
