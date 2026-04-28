# Pomodoro Timer

A web-based Pomodoro Timer built with Python, Flask, and vanilla JavaScript. The timer runs on a Flask backend and is controlled through a clean browser interface — no page reloads required.

> **Reference:** [Pomodoro Timer GUI in Python by NeuralNine](https://www.youtube.com/watch?v=FJeXp5yZd-g)

---

## What is the Pomodoro Technique?

The Pomodoro Technique is a time management method that breaks work into focused intervals (traditionally 25 minutes), separated by short breaks. After every 4 Pomodoros, a longer break is taken.

| Session | Duration |
|---|---|
| Pomodoro (work) | 25 minutes |
| Short Break | 5 minutes |
| Long Break (every 4 Pomodoros) | 15 minutes |

---

## Features

- Automatic session cycling — Pomodoro → Short Break → Long Break → repeat
- Live countdown display, updated every second via polling
- Color-coded timer display by session type
- Progress bar showing time elapsed in the current session
- Pomodoro completion counter
- Random productivity tips displayed on each break, with a button to get a new one
- Alarm sound when a session ends, with a mute/unmute toggle
- Responsive layout for desktop and mobile

---

## Requirements

- Python 3.6+
- Flask

Install Flask with:

```bash
pip install flask
```

---

## File Structure

```
project/
├── main.py              # Flask backend — routes and timer logic
├── timer.py             # Original tkinter desktop version (reference)
├── templates/
│   └── index.html       # Frontend UI
└── static/
    └── alarm.wav        # Alarm sound played at end of each session
```

> **Note:** Flask expects HTML templates in a `templates/` folder and static files (audio, images, CSS) in a `static/` folder.

---

## How to Run

```bash
python main.py
```

Then open your browser and go to:

```
http://127.0.0.1:5000
```

---

## Usage

| Button | Action |
|---|---|
| **Start** | Begins the current session countdown |
| **Pause / Resume** | Toggles the timer on and off |
| **Reset** | Stops the timer and resets everything to defaults |
| **New Tip** | Displays a new random productivity tip |
| **Mute / Unmute Alarm** | Toggles the end-of-session alarm sound |

The timer cycles automatically — when a Pomodoro ends, a break begins; when the break ends, the next Pomodoro starts. No manual intervention needed.

---

## API Routes

The frontend communicates with the Flask backend via these endpoints:

| Method | Route | Description |
|---|---|---|
| `GET` | `/` | Serves the main page |
| `POST` | `/start` | Starts the timer |
| `POST` | `/pause` | Toggles pause/resume |
| `POST` | `/reset` | Resets timer and counter to defaults |
| `GET` | `/status` | Returns current timer state as JSON |
| `POST` | `/new_tip` | Returns a new random tip as JSON |

### `/status` response example

```json
{
  "mode": "pomodoro",
  "time": "24:35",
  "pomodoros": 2,
  "paused": false,
  "tip": "Drink water",
  "total_seconds": 1500,
  "remaining_seconds": 1475
}
```

---

## Timer Colors

| Mode | Color |
|---|---|
| Pomodoro | Red |
| Short Break | Green |
| Long Break | Blue |

---

## Notes

- The alarm sound requires a user interaction (click) on the page before the browser will allow it to play — this is a standard browser audio policy.
- `timer.py` is a standalone tkinter desktop version of the timer included for reference. It does not need to be run alongside the Flask app.
- To enable debug mode during development, replace `app.run()` with `app.run(debug=True)` in `main.py`.

---

## Licence

This project is provided for educational purposes only as part of the course CST8002-Programming Language Research Project at Algonquin College, Ottawa, ON, Canada.
