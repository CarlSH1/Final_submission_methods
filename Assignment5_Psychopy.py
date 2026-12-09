# Assignment 4 and 5 reading experiment

# CR: Imports and settings
from psychopy import visual, event, core, gui, sound
import random
import os
import pandas as pd

# CR: Practice text and Text ABC.
PRACTICE_TEXT = """
A student took a blue notebook to the library, sat near the window,
and began to read.
"""

TEXTS = {
    "A": """
A community garden stood behind the town library. Every Saturday, neighbours
met to water plants and clear paths. In spring, they planted carrots and beans
in six wooden boxes. A retired teacher recorded the weather and the group's
work in a notebook. During a dry month, they watered the plants with rainwater
collected from the library roof in two barrels. By late summer, the vegetables
were ready. The neighbours shared the harvest at a meal and agreed to plant
the same crops again.
""",
    "B": """
An old workshop near the harbour opened to visitors once a month. Volunteers
repaired wooden furniture donated by residents. One autumn, a restaurant gave
them twelve chairs. Most needed fresh paint, but four had loose legs. A carpenter
showed the volunteers how to repair the joints. Each chair received a label
showing when the work was finished. They painted the chairs dark green and left
them to dry by the windows. Afterwards, they delivered them to a youth centre
for drawing and board games.
""",
    "C": """
A walking path followed the river beside the village, but a damaged bridge had
blocked the full route for years. In early summer, the council hired builders
to replace it with a wider wooden bridge. They closed the nearby path during
the work, added railings and fitted strips to improve grip in wet weather.
Volunteers then placed three benches along the route, including one facing
a pool where ducks gathered. On opening weekend, residents walked the complete
path together and ate lunch at the new benches.
""",
}

FULL_SCREEN = False
MUSIC_VOLUME = 0.4
MUSIC_START = 10
SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__))
DATA_FOLDER = os.path.join(SCRIPT_FOLDER, 'data')
SOUND_FOLDER = os.path.join(SCRIPT_FOLDER, 'sounds')

# CR: Each sequence contains (audio condition and text).
# Each section pairs audio with a text.
sequences = [
    [('silence', 'A'), ('instrumental', 'B'), ('lyrics', 'C')],
    [('instrumental', 'C'), ('lyrics', 'A'), ('silence', 'B')],
    [('lyrics', 'B'), ('silence', 'C'), ('instrumental', 'A')]
]
sequence_numbers = [1, 2, 3]
random.shuffle(sequence_numbers)
sequence_number = sequence_numbers[0]
assigned_sequence = sequences[sequence_number - 1]

#CR: Consent.
consent = gui.Dlg(title='Reading task', labelButtonOK='I consent',
    labelButtonCancel='Decline')
consent.addText(
    'Thank you for taking part in this reading experiment.\n\n'
    'You will practise and read three example texts, one word at a time.\n'
    'One text has music with lyrics, one instrumental music, and one silence.\n'
    'Try to remember their content.\n\n'
    'Reading may cause mild fatigue.\n'
    'Music may be distracting. Adjust the headphones to a comfortable volume.\n'
    'Participation is voluntary. Press "Escape" at any time to stop.\n'
    '"Escape" saves partial results, marked as incomplete.\n'
    'Data are saved on this laptop and can be removed upon request.\n'
    'However, identifying your anonymous results later will not be possible.\n'
    'You can ask questions before deciding whether to consent.')
consent.show()
if not consent.OK:
    core.quit()

#CR: Participant number, result lists, music and window
os.makedirs(DATA_FOLDER, exist_ok=True)
participant_id = 'P' + str(random.randint(10000000, 99999999))
while os.path.exists(os.path.join(DATA_FOLDER, participant_id + '_words.csv')):
    participant_id = 'P' + str(random.randint(10000000, 99999999))
word_results = []
text_results = []
completed_session = 0

#MM: loops
music = {
    'lyrics': sound.Sound(os.path.join(SOUND_FOLDER, 'go_lyrics.mp3'),
        startTime=MUSIC_START, loops=-1,
        volume=MUSIC_VOLUME, autoLog=False),
    'instrumental': sound.Sound(os.path.join(SOUND_FOLDER, 'go_instrumental.mp3'),
        startTime=MUSIC_START, loops=-1,
        volume=MUSIC_VOLUME, autoLog=False)
}
win = visual.Window(size=(1100, 760), fullscr=FULL_SCREEN,
        units='pix', color='black', autoLog=False)
text = visual.TextStim(win, text='', color='white', height=26,
        wrapWidth=950, autoLog=False)
clock = core.Clock()

#MM: functions.

def stop_music():
    for recording in music.values():
        recording.stop()


def save_data():
    for row in word_results + text_results:
        row['participant'] = participant_id
        row['sequence'] = sequence_number
        row['informed_consent'] = 1
        row['completed_session'] = completed_session
        row['pilot'] = 1
        row['audio_implemented'] = 1
    prefix = os.path.join(DATA_FOLDER, participant_id)
    if word_results:
        pd.DataFrame(word_results).to_csv(prefix + '_words.csv', index=False)
    if text_results:
        pd.DataFrame(text_results).to_csv(prefix + '_totals.csv', index=False)


def quit_experiment():
    stop_music()
    save_data()
    core.quit()


def show(message, height=26):
    text.text = message
    text.height = height
    text.draw()
    win.flip()
    keys = event.waitKeys(keyList=['space', 'escape'])
    if keys[0] == 'escape':
        quit_experiment()
        
#VI:
try:
    #VI: headphone check and a short silent practice
    music['lyrics'].play()
    show('Put on the headphones.\n\n'
         'Use the computer volume keys to set a comfortable listening level.\n'
         'Keep the same volume throughout the three readings.\n\n'
         'Press "Space" when the volume is comfortable.')
    stop_music()
    show('Read each text carefully and try to remember its content.\n\n'
         'Tap "Space" to advance one word. You cannot go back.\n'
         'Press "Escape" to stop.\n\nPress "Space" to practise.')
    for word in PRACTICE_TEXT.split():
        show(word, height=45)
    show('Practice finished.\n\nPress "Space" to begin the three texts.')

    # VI: Read each text and measure every word.
    for block in range(3):
        condition, text_id = assigned_sequence[block]
        show('Text ' + str(block + 1) + ' of 3.\n\n'
             'Read carefully and remember the content.\n\n'
             'Press "Space" to begin.')
        words = TEXTS[text_id].split()
        total_reading_time = 0

        for word_index in range(len(words)):
            text.text = words[word_index]
            text.height = 45
            text.draw()
            event.clearEvents()
            win.callOnFlip(clock.reset)
            if word_index == 0 and condition != 'silence':
                win.callOnFlip(music[condition].play)
            win.flip()
            keys = event.waitKeys(keyList=['space', 'escape'], timeStamped=clock)
            key, reaction_time = keys[0]
            if key == 'escape':
                quit_experiment()

            rt_ms = reaction_time * 1000
            word_results.append({
                'condition': condition, 'text_id': text_id,
                'block': block + 1, 'word_index': word_index + 1,
                'word': words[word_index], 'rt_ms': rt_ms})
            total_reading_time += rt_ms

        stop_music()
        #VI: Total is only saved after the whole text has been completed.
        text_results.append({
            'condition': condition, 'text_id': text_id, 'block': block + 1,
            'n_words': len(words), 'total_reading_time_ms': total_reading_time})
        save_data()
        if block < 2:
            show('Take a short break.\n\nPress Space when you are ready.')

    #VI: Finish and save the completed session
    completed_session = 1
    save_data()
    show('Thank you for participating!\n\nPress "Space" to finish and let the instructors know.')
except Exception:
    save_data()
    raise
finally:
    stop_music()
    win.close()
core.quit()
