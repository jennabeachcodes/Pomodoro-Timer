# Assignment 3 - CST8002
# Pomodoro Timer by Jenna Beach / 040777966
# Backend with Python and Flask

# Reference
# Pomodoro Timer GUI in Python by NeuralNine
# https://www.youtube.com/watch?v=FJeXp5yZd-g

# Import Libraries
# Flask web framework, render HTML, and JSON responses
from flask import Flask, render_template, jsonify
import threading # Runs timer in separate thread
import time # Time-related/Sleep functions
import random # Used to select random break tips

# Initialize Flask app
app = Flask(__name__)

'''
---------------------------
 Timer Variables
---------------------------
'''
timer_seconds = 25 * 60 # Timer countdown in seconds
timer_mode = 'pomodoro' # Timer mode
paused = False # Pause Timer
running = False # Run Timer
pomodoros_completed = 0 # Pomodoro Counter

'''
---------------------------
 Pomodoro Break Tips
---------------------------
'''
tips = [
    "Tidy your desk",
    "Read an article",
    "Take a walk",
    "Have a healthy snack",
    "Go outside",
    "Drink water",
    "Stretch!",
    "Empty the dishwasher"
]

# Randomize Tips
current_tip = random.choice(tips)

'''
---------------------------
 Timer Thread Logic
---------------------------
'''
def timer_thread():

    global timer_seconds, paused, running, pomodoros_completed, timer_mode

    # Loops while timer is running and time remains
    while running and timer_seconds > 0:
        if not paused:
            # Wait 1 sec
            time.sleep(1)
            # Decrease timer by 1 sec
            timer_seconds -= 1
        else:
            # When paused, shorter sleep for quick resume
            time.sleep(0.1)

    # Timer finished — switch modes if still running
    if timer_seconds == 0 and running:
        if timer_mode == 'pomodoro':
            pomodoros_completed += 1 # add 1 to Pomodoro count
            # Every 4 Pomodoro = long break
            if pomodoros_completed % 4 == 0:
                timer_mode = 'long_break'
                timer_seconds = 15 * 60 # 15 min break
            else:
                timer_mode = 'short_break'
                timer_seconds = 5 * 60 # 5 min break
        else:
            # Break finished, return go Pomodoro session
            timer_mode = 'pomodoro'
            timer_seconds = 25 * 60 #Reset to 25 mins

        # Start the next session on new thread
        threading.Thread(target=timer_thread).start()

'''
---------------------------
Flask Routes 
---------------------------
'''
# Starts timer if not running
@app.route('/start', methods=['POST'])
def start():
    global running, paused
    if not running:
        running = True # Timer is running
        paused = False # Timer not paused
        # Start new thread the counts down timer
        threading.Thread(target=timer_thread).start()
    return jsonify(success=True) # Sends success message

# Pause / Resume timer
@app.route('/pause', methods=['POST'])
def pause():
    global paused
    paused = not paused
    return jsonify(paused=paused) # Sends current pause state

# Reset timer to 25 mins, counter to 0
@app.route('/reset', methods=['POST'])
def reset():
    global running, paused, timer_seconds, timer_mode, pomodoros_completed
    running = False # Stop timer
    paused = False # Timer not paused
    timer_mode = 'pomodoro' # Reset mode to pomodoro
    timer_seconds = 25 * 60 # Reset timer to 25 mins
    pomodoros_completed = 0 # Reset counter to 0
    return jsonify(success=True) # Sends success message

# Current state of timer / mode
@app.route('/status')
def status():
    # Converts secs into mins.
    minutes, seconds = divmod(timer_seconds, 60)

    # Define default session lengths for each mode
    if timer_mode == 'pomodoro':
        total_seconds = 25 * 60
    elif timer_mode == 'short_break':
        total_seconds = 5 * 60
    elif timer_mode == 'long_break':
        total_seconds = 15 * 60
    else:
        total_seconds = timer_seconds  # Else clause

    # Sends timer info in JSON format
    return jsonify(
        mode=timer_mode,
        time=f"{minutes:02d}:{seconds:02d}",
        pomodoros=pomodoros_completed,
        paused=paused,
        tip=current_tip,
        total_seconds=total_seconds,
        remaining_seconds=timer_seconds
    )

# New tip at random
@app.route('/new_tip', methods=['POST'])
def new_tip():
    global current_tip
    current_tip = random.choice(tips) # Chooses new tip at random from list
    return jsonify(tip=current_tip) # Sends back tip

# Loads main web page (index.html)
@app.route('/')
def index():
    return render_template('index.html')

'''
---------------------------
App Entry Point
---------------------------
'''
if __name__ == '__main__':
    # Run Flask server
    app.run()
    #app.run(debug=True)