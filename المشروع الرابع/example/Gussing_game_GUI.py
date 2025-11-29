# import tkinter as tk
# from tkinter import messagebox
# import random

# # المتغيرات العامة
# attempts = 0
# attempts_list = []
# rand_number = random.randint(1, 10)

# # دالة إعادة ضبط اللعبة
# def reset_game():
#     global attempts, rand_number
#     attempts = 0
#     rand_number = random.randint(1, 10)
#     entry_guess.delete(0, tk.END)
#     label_feedback.config(text="Guess a number between 1 and 10!")

# # دالة عرض أفضل نتيجة
# def show_score():
#     if not attempts_list:
#         messagebox.showinfo("High Score", "There is no high score yet!")
#     else:
#         messagebox.showinfo("High Score", f"The current high score is {min(attempts_list)} attempts")

# # دالة عند الضغط على زر التخمين
# def check_guess():
#     global attempts
#     guess = entry_guess.get()
    
#     try:
#         guess = int(guess)
#         if guess < 1 or guess > 10:
#             raise ValueError
#         attempts += 1

#         if guess == rand_number:
#             attempts_list.append(attempts)
#             messagebox.showinfo("Result", f"Correct! You guessed it in {attempts} attempts.")
#             play_again = messagebox.askyesno("Play Again?", "Would you like to play again?")
#             if play_again:
#                 show_score()
#                 reset_game()
#             else:
#                 root.quit()
#         elif guess < rand_number:
#             label_feedback.config(text="Too low! Try again.")
#         else:
#             label_feedback.config(text="Too high! Try again.")

#     except ValueError:
#         messagebox.showwarning("Invalid Input", "Please enter a number between 1 and 10.")

# # إنشاء نافذة البرنامج
# root = tk.Tk()
# root.title("Guessing Game")

# # المكونات
# label_name = tk.Label(root, text="Welcome to the Guessing Game!", font=("Arial", 14))
# label_name.pack(pady=10)

# label_feedback = tk.Label(root, text="Guess a number between 1 and 10!", font=("Arial", 12))
# label_feedback.pack(pady=10)

# entry_guess = tk.Entry(root, font=("Arial", 12))
# entry_guess.pack(pady=5)

# btn_guess = tk.Button(root, text="Submit Guess", command=check_guess)
# btn_guess.pack(pady=5)

# btn_score = tk.Button(root, text="Show High Score", command=show_score)
# btn_score.pack(pady=5)

# btn_exit = tk.Button(root, text="Exit", command=root.quit)
# btn_exit.pack(pady=10)

# # تشغيل الواجهة
# root.mainloop()


# +-------------------------------------------------------+
# |         Guessing Game - Tkinter GUI (Main Window)     |
# +-------------------------------------------------------+
# |  Label: "Hello, welcome to the Guessing Game!"        |
# |                                                       |
# |  Label: [Score Label]                                 |
# |         >> Shows: "No high score yet. Start playing!"|
# |                                                       |
# |  Button: [ Start Game ]                               |
# |         >> Starts the game, enables input and guess   |
# |                                                       |
# |  Label: "Guess a number between 1 and 10:"            |
# |                                                       |
# |  Entry: [                   ]                         |
# |         >> Input field where player types a number    |
# |                                                       |
# |  Button: [ Submit Guess ]                             |
# |         >> Checks if the guess is correct             |
# |                                                       |
# |  Label: [Hint Label]                                  |
# |         >> Dynamic: "Hint: Try a higher/lower number" |
# +-------------------------------------------------------+


print("__________________________________________________________________________________________")
import random
import tkinter as tk
from tkinter import messagebox

attempts_list = []
players_scores = {}
rand_number = 0
attempts = 0
player_name = ""

def show_score():
    if not attempts_list:
        score_label.config(text="No high score yet.")
    else:
        score_label.config(text=f"High score: {min(attempts_list)} attempts")

def start_game():
    global rand_number, attempts, player_name
    rand_number = random.randint(1, 100)
    attempts = 0
    player_name = name_entry.get().strip()
    
    if not player_name:
        messagebox.showwarning("Missing Name", "Please enter your name before starting.")
        return
    
    guess_entry.config(state="normal")
    submit_button.config(state="normal")
    play_button.config(state="disabled")
    hint_label.config(text="")
    attempts_label.config(text="Attempts: 0")
    score_label.config(text="Game started! Guess a number between 1 and 100.")

def check_guess():
    global attempts
    try:
        guess = int(guess_entry.get())
        if guess < 1 or guess > 100:
            raise ValueError("Out of range")
        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")
        
        if guess == rand_number:
            messagebox.showinfo("Winner!", f"Correct! You guessed it in {attempts} attempts.")
            attempts_list.append(attempts)
            players_scores[player_name] = attempts
            show_score()
            show_leaderboard()
            play_again_prompt()
        elif guess < rand_number:
            hint_label.config(text="Hint: Higher!")
        else:
            hint_label.config(text="Hint: Lower!")
    except ValueError:
        messagebox.showerror("Invalid Input", "Enter a number between 1 and 100.")

def play_again_prompt():
    play_again = messagebox.askyesno("Play Again?", "Would you like to play again?")
    if play_again:
        play_button.config(state="normal")
        guess_entry.delete(0, tk.END)
        guess_entry.config(state="disabled")
        submit_button.config(state="disabled")
    else:
        root.quit()

def show_leaderboard():
    leaderboard = "\n".join([f"{name}: {score} attempts" for name, score in sorted(players_scores.items(), key=lambda x: x[1])])
    leaderboard_label.config(text=f"Leaderboard:\n{leaderboard}")

# واجهة المستخدم
root = tk.Tk()
root.title("Guessing Game - Tkinter GUI")

tk.Label(root, text="Enter your name:", font=("Helvetica", 12)).pack(pady=5)
name_entry = tk.Entry(root, font=("Helvetica", 12))
name_entry.pack(pady=5)

score_label = tk.Label(root, text="No high score yet.", font=("Helvetica", 12))
score_label.pack(pady=5)

play_button = tk.Button(root, text="Start Game", font=("Helvetica", 12), command=start_game)
play_button.pack(pady=5)

tk.Label(root, text="Guess a number between 1 and 100:", font=("Helvetica", 12)).pack(pady=5)
guess_entry = tk.Entry(root, font=("Helvetica", 12), state="disabled")
guess_entry.pack(pady=5)

submit_button = tk.Button(root, text="Submit Guess", font=("Helvetica", 12), command=check_guess, state="disabled")
submit_button.pack(pady=5)

attempts_label = tk.Label(root, text="Attempts: 0", font=("Helvetica", 12))
attempts_label.pack(pady=5)

hint_label = tk.Label(root, text="", font=("Helvetica", 12))
hint_label.pack(pady=5)

leaderboard_label = tk.Label(root, text="", font=("Helvetica", 12), justify="left")
leaderboard_label.pack(pady=10)

root.mainloop()

