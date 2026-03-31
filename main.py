# Reference
# Pomodoro Timer GUI in Python by NeuralNine
# https://www.youtube.com/watch?v=FJeXp5yZd-g

# Import Libraries
import random
import time
import threading
import tkinter as tk
from tkinter import ttk #tabs

class PomodoroTimer:

    # UI
    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("600x300") #size in pixels
        self.root.title("Pomodoro Timer")

        self.s = ttk.Style()
        self.s.configure("TNotebook.Tab", font=("Arial", 16))
        self.s.configure("TButton", font=("Arial", 16))

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", pady=10, expand=True)

        # Individual Tabs
        self.tab1 = ttk.Frame(self.tabs, width=600, height=100)
        self.tab2 = ttk.Frame(self.tabs, width=600, height=100)
        self.tab3 = ttk.Frame(self.tabs, width=600, height=100)

        # Pomodoro Timer
        self.pomodoro_timer_label = ttk.Label(self.tab1, text="25:00", font=("Arial", 48))
        self.pomodoro_timer_label.pack(pady=20)

        # Short Break
        self.short_break_timer_label = ttk.Label(self.tab2, text="05:00", font=("Arial", 48))
        self.short_break_timer_label.pack(pady=20)

        # Long Break
        self.long_break_timer_label = ttk.Label(self.tab3, text="15:00", font=("Arial", 48))
        self.long_break_timer_label.pack(pady=20)

        self.tabs.add(self.tab1, text="Pomodoro")
        self.tabs.add(self.tab2, text="Short Break")
        self.tabs.add(self.tab3, text="Long Break")

        self.grid_layout = ttk.Frame(self.root)
        self.grid_layout.pack(pady=10)

        # Buttons
        self.start_button = ttk.Button(self.grid_layout, text="Start", command=self.start_timer_thread)
        self.start_button.grid(row=0, column=0)

        self.pause_button = ttk.Button(self.grid_layout, text="Pause", command=self.pause_clock)
        self.pause_button.grid(row=0, column=1)

        self.reset_button = ttk.Button(self.grid_layout, text="Reset", command=self.reset_clock)
        self.reset_button.grid(row=0, column=2)

        self.pomodoro_counter_label = ttk.Label(self.grid_layout, text="Pomodoros: 0", font=("Arial", 16))
        self.pomodoro_counter_label.grid(row=1, column=0, columnspan=3, pady=10)

        # Pomodoro Tips/Ideas at Random
        self.tips = [
            "Tip #1 - Tidy your desk",
            "Tip #2 - Read an article",
            "Tip #3 - Take a walk",
            "Tip #4 - Have a healthy snack",
            "Tip #5 - Go outside",
            "Tip #6 - Drink water",
            "Tip #7 - Stretch!",
            "Tip #8 - Empty the dishwasher"
        ]

        self.tip_label = ttk.Label(self.root, text=random.choice(self.tips), font=("Arial", 14), wraplength=550)
        self.tip_label.pack(pady=10)

        # New Random Tip
        self.new_tip_button = ttk.Button(self.root, text="Randomize", command=self.show_random_tip)
        self.new_tip_button.pack(pady=5)

        self.pomodoros = 0
        self.pause = False
        self.stopped = False

        self.root.mainloop()

    # Start Timer Thread
    def start_timer_thread(self):
        self.tabs.select(0)
        t = threading.Thread(target=self.start_timer)
        t.start()

    # Start Clock
    def start_timer(self):
        self.pause = False
        self.stopped = False
        timer_id = self.tabs.index(self.tabs.select()) + 1

        # Pomodoro Session (25mins)
        if timer_id == 1:
            full_seconds = 60 * 25
            while full_seconds > 0 and not self.stopped:
                if self.pause:
                    time.sleep(0.5)
                    continue
                minutes, seconds = divmod(full_seconds, 60)
                self.pomodoro_timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
                self.root.update()
                time.sleep(1)
                full_seconds -= 1
            if not self.stopped and not self.pause:
                self.pomodoros += 1
                self.pomodoro_counter_label.config(text=f"Pomodoros: {self.pomodoros}")
                self.show_random_tip()
                # Long Break
                if self.pomodoros % 4 == 0:
                    self.tabs.select(2)
                # Short Break
                else:
                    self.tabs.select(1)
                self.start_timer()

        # Short Break (5mins)
        elif timer_id == 2:
            full_seconds = 60 * 5
            while full_seconds > 0 and not self.stopped:
                if self.pause:
                    time.sleep(0.5)
                    continue
                minutes, seconds = divmod(full_seconds, 60)
                self.short_break_timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
                self.root.update()
                time.sleep(1)
                full_seconds -= 1
            if not self.stopped and not self.pause:
                self.show_random_tip()
                self.tabs.select(0) # Back to Pomodoro tab
                self.start_timer()

        # Long Break (15mins)
        elif timer_id == 3:
            full_seconds = 60 * 15
            while full_seconds > 0 and not self.stopped:
                if self.pause:
                    time.sleep(0.5)
                    continue
                minutes, seconds = divmod(full_seconds, 60)
                self.long_break_timer_label.config(text=f"{minutes:02d}:{seconds:02d}")
                self.root.update()
                time.sleep(1)
                full_seconds -= 1
            if not self.stopped or self.pause:
                self.show_random_tip()
                self.tabs.select(0) # Back to Pomodoro tab
                self.start_timer()

        else:
            print("Invalid Timer ID")

    # Pause Clock
    def pause_clock(self):
        self.pause = not self.pause
        if self.pause:
            self.pause_button.config(text="Resume")
        else:
            self.pause_button.config(text="Pause")

    # Reset Clock
    def reset_clock(self):
        self.stopped = True
        self.pause = False
        self.pomodoros = 0
        self.pomodoro_timer_label.config(text="25:00")
        self.short_break_timer_label.config(text="05:00")
        self.long_break_timer_label.config(text="15:00")
        self.pomodoro_counter_label.config(text="Pomodoros: 0")


    # Display Pomodoro Tips/Ideas at Random
    def show_random_tip(self):
        new_tip = random.choice(self.tips)
        self.tip_label.config(text=new_tip)

PomodoroTimer() # Create instance