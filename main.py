from tkinter import *
from tkinter import messagebox
from random import choice
import pandas

# ---------------------------- VARIABLES ----------------------------------
root = Tk()
root.title("Typing Speed Test")
root.state("zoomed")

df = pandas.read_csv("words.csv", header=None)
words = df.iloc[0].tolist()

word_labels = []
current_word = ""
chars = 0
points = 0
timer_id = None
game_on = False


# --------------------------- METHODS ---------------------------------
def start():
    game_mode(is_on=True)
    stats_reset()

    # Set words labels and current word
    for label in word_labels:
        rand_word = get_random_word()
        label.config(text=rand_word)
    set_current_word()

    word_entry.config(state="normal")
    start_button.config(state="disabled")
    restart_button.config(state="normal")

    timer()


def end_game():
    game_mode(is_on=False)

    # Result Info
    messagebox.showinfo("Game End", message=f"WPM (Words Per Minute): {points}\n"
                                            f"CPM (Chars Per Minute): {chars}")

    stats_reset()

    for label in word_labels:
        label.config(text="WORD")

    word_entry.config(state="disabled")
    start_button.config(state="normal")
    restart_button.config(state="disabled")


def stats_reset():
    global points
    global current_word
    global timer_id
    global chars

    current_word = ""
    set_points(reset_points=True)
    chars = 0
    word_entry.delete(0, END)

    if timer_id is not None:
        root.after_cancel(timer_id)  # type: ignore


def timer(secs=59):
    global timer_id
    timer_label.config(text=f"00:{secs:02}")

    if secs <= 0:
        end_game()
        return

    timer_id = root.after(1000, timer, secs-1)


def check_word(key):
    global chars

    entered_word = word_entry.get().strip()

    if entered_word == current_word and game_on:
        set_points()
        chars += len(entered_word)
        word_entry.delete(0, END)
        next_word()


def next_word():
    for i in range(len(word_labels)-1):
        word_labels[i].config(text=word_labels[i+1]["text"])

    word_labels[-1].config(text=get_random_word())
    set_current_word()


def get_random_word():
    return choice(words)


def set_current_word():
    global current_word
    current_word = word_labels[0]["text"]


def set_points(reset_points=False):
    global points
    points += 1

    if reset_points:
        points = 0

    points_label.config(text=points)


def game_mode(is_on: bool):
    global game_on
    game_on = is_on


# --------------------------- OBJECTS ---------------------------------
Label(root, text="Typing Speed Test", anchor="n", font=("Ariel", 50)).pack(pady=(20, 30))

start_button = Button(root, text="Start", width=10, height=1, font=("Ariel", 20), bg="#E6E6E6", command=start)
start_button.pack()

# Words part
words_frame = Frame(root)
words_frame.pack(pady=(90, 10))

word_entry = Entry(width=25, font=("Ariel", 15), justify="center", state="disabled")
word_entry.bind("<KeyRelease>", check_word)
word_entry.pack(pady=10)

for i in range(5):
    word = Label(words_frame, text="WORD", font=("Ariel", 20))
    word.pack(side=LEFT, padx=10)
    word_labels.append(word)

# Points, timer part
counter_frame = Frame(root)
counter_frame.pack(pady=(75, 10))

timer_label = Label(counter_frame, text="01:00", font=("Ariel", 30))
timer_label.pack(side=LEFT, padx=40)

Label(counter_frame, text="Points:", font=("Ariel", 30)).pack(side=LEFT, padx=(70, 10))
points_label = Label(counter_frame, text="0", font=("Ariel", 30))
points_label.pack(side=LEFT, padx=10)

# Restart button
restart_button = Button(root, text="Restart", width=10, height=1, font=("Ariel", 20), bg="#E6E6E6", command=start, state="disabled")
restart_button.pack(pady=20)


# --------------------------- PROGRAM ---------------------------------
root.mainloop()
