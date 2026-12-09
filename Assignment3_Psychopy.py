from psychopy import visual, event, core, gui, data
import random
import os
import pandas as pd

##MT
##Consent box:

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
##MM
#Creating a consent dialogue:
consent = gui.Dlg(
    title='Study Information',
    labelButtonOK='OK',
    labelButtonCancel='Cancel') 

#Adding the text and show the box:
consent.addText(consent_text)
consent.show()

#Quit the experiment if participant withdraws consent: 
if not consent.OK:
    core.quit()

informed_consent = 1

#A list to collect the results is made:
results = []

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

##Participant id
participant_id = f'P{random.randint(10000, 99999)}'

#CR
#Creating a folder for the results:
os.makedirs('logfiles self-paced reading', exist_ok=True)
logfile_name = f'logfiles self-paced reading/{participant_id}_results.csv'

##Congurent story:
story = """One Thursday afternoon, 40 CogSci students from Aarhus packed up their bags and took a bus to a small cabin in Jutland. The goal was simple: escape lectures, assignments, and constant debates about how the brain works.
After settling in, a few students walked toward the nearby town to buy snacks. Along the way, they heard music blasting from a distance and noticed a sign for a big party. Curious, they decided to check it out.
When they stepped inside, they were greeted by guests partying, dancing, and having fun. The house was fancy and lit up, with a big, shiny disco ball hanging from the decorated ceiling.
The host had organized an '80s party, and before the students could leave unnoticed, the host spotted their confused faces and invited them to join.
However, he appeared to be dissatisfied with the CogSci students' outfits and shortly afterward brought out fancy outfits. With the students now dressed to impress, the night could continue.
By midnight, everyone was dancing, wondering if cognitive science could ever explain what had just happened."""

#VI
##Making a control condition of the unaltered story; a list where each item is a word from the story
control_cond = story.split() 

##Making the surprise condition and changing usual word to surprising word
surprise_cond = control_cond.copy() 

control_targets = ['bus', 'greeted', 'continue.']
surprise_targets = ['gearshift', 'bazooka', 'chair.']

#Inserting the surprise word in the location of control_target for each item of the list, [i].
#Replacing the target words in the surprise story by each item of the list [i].
for i in range(len(control_targets)):
    target_i = control_cond.index(control_targets[i])
    surprise_cond[target_i] = surprise_targets[i]
    
target_indices = [control_cond.index(target) for target in control_targets] #Finding the positions of the target words

#Randomly assign the conditions
conditions = ['control', 'surprise']

##Assign conditions evenly between participants
cond_file = "last_condition.txt"

if os.path.exists(cond_file):
    with open(cond_file, "r") as f:
        last_cond = f.read().strip()
else:
    last_cond = "surprise"

assigned_cond = "surprise" if last_cond == "control" else "control"

#Select the correct story/trial
tokens_to_present = control_cond if assigned_cond == "control" else surprise_cond

#CR

#Window
win = visual.Window(
    size=(1000, 700), units='pix', color='black', fullscr=False)

text = visual.TextStim(win, text='+', color='pink', height=48, units='pix')

#Text function
def show(message):
    text.text = message
    text.draw()
    win.flip()

#Creating a clock to measure reaction time:
clock = core.Clock()
event.clearEvents() #Clear key press events (just in case)

##Instructions:
show('You will read a story, presented one word at a time.\n'
     'Press "Space" to see the next word.\n'
     'Press "Escape" if you wish to stop the experiment.\n\n'
     'Press any key when you are ready to begin.')

event.waitKeys() #Wait for keypress
show('+') 
core.wait(0.8) #Show fixation cross fro only 0.8 seconds

#MT
#Present each word of the story and record how long the participant takes to press space:
for word_index in range(len(tokens_to_present)):
    
    #Clear earlier keypress events
    event.clearEvents()
    
    text.text = tokens_to_present[word_index]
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
    #MM
    #Save the data from the current trial in the results list:
    results.append({
        'participant': participant_id,
        'language': language,
        'age': age,
        'informed_consent': informed_consent,
        'condition': assigned_cond,
        'word_index': word_index,
        'word': tokens_to_present[word_index],
        'is_surprising': int(assigned_cond == 'experimental'and word_index in target_indices),
        'rt_ms': reaction_time * 1000})
#VI
#Save the results in the logfiles folder made in the beggining
#As data is stored locally on computer, it will be transfered to UCloud afterwards
df = pd.DataFrame(results)
df.to_csv(logfile_name, index=False)

with open(cond_file, "w") as f:
    f.write(assigned_cond)

#Closing of with a goodbye-screen
show('Thank you for participating!\nWe appriciate your time.\n\nPress any key to finish.')

#Wait for the participant to press a key and close
event.waitKeys()
win.close()
core.quit
