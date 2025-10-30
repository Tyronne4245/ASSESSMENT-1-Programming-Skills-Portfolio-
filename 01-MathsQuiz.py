import tkinter as tk
from tkinter import messagebox
import random

def main():
    main = tk.Tk()  # Changed from main_window to main
    app = MathQuizApp(main)
    main.mainloop()

class MathQuizApp:
    # Manages basically everything
    def __init__(self, main):  # Initial settings for the application
        self.main = main 
        self.main.title("Math Quiz")
        self.Score = 0  # Counts the Score
        self.Attempts = 0  # Counts the Attempts
        self.Difficulty = 1  # Initial Difficulty Value
        self.CurQuest = None  # Current Question
        self.CurAns = None  # Current Answer
        self.Retry = False  # Retry Track
        self.create_widgets()  # GUI elements

    def create_widgets(self):  # Function for the menu 
        self.DisplayMenu()

    def DisplayMenu(self):  # Function for displaying difficulty
        self.MenuFR = tk.Frame(self.main)
        self.MenuFR.pack(padx=10, pady=10)

        self.menu_label = tk.Label(self.MenuFR, text='Pick the difficulty for your quiz', font=('Roboto', 14))
        self.menu_label.pack(pady=10)

        self.easy_button = tk.Button(self.MenuFR, text='1. Easy', command=lambda: self.StartQuiz(1))
        self.easy_button.pack(pady=5)

        self.moderate_button = tk.Button(self.MenuFR, text='2. Moderate', command=lambda: self.StartQuiz(2))
        self.moderate_button.pack(pady=5)

        self.advanced_button = tk.Button(self.MenuFR, text='3. Advanced', command=lambda: self.StartQuiz(3))
        self.advanced_button.pack(pady=5)

    def StartQuiz(self, difficulty):  # Function for starting the quiz with the difficulty of your choosing
        self.Difficulty = difficulty  # These are all the initial values
        self.Score = 0
        self.Attempts = 0
        self.Retry = False  # Resets the retry flag
        self.MenuFR.pack_forget()  # Deletes the difficulty menu

        self.QuizFR = tk.Frame(self.main)  # Frame for the Quiz
        self.QuizFR.pack(padx=10, pady=10)

        self.ProbLabel = tk.Label(self.QuizFR, text='Problem Here', font=("Roboto", 14))  # Placeholder for the question
        self.ProbLabel.pack(pady=10)

        self.AnsEntry = tk.Entry(self.QuizFR, font=('Roboto', 14))  # Where you can insert your answer
        self.AnsEntry.pack(pady=10)

        self.submit_button = tk.Button(self.QuizFR, text='Submit', command=self.ChkAns)  # Submit your answer
        self.submit_button.pack(pady=10)

        self.DisplayNext()

    def DisplayNext(self):  # Function for showing the math question
        self.Retry = False  # Resets retry no matter

        num1, num2 = self.RandomInt(self.Difficulty)  # Randomizes the numbers for the question
        operation = self.DecideOpt()  # Randomizes the Operation for the question
        self.CurQuest = f"{num1} {operation} {num2} ="  # Sets up the Question
        self.CurAns = self.EvalAns(num1, num2, operation)  # Sets up the Answer 

        self.ProbLabel.config(text=self.CurQuest)  # Updates the text from the label with the current question
        self.AnsEntry.delete(0, tk.END)  # Clears the answer

    def RandomInt(self, difficulty):  # Function for choosing the number of digits depending on the chosen difficulty
        if difficulty == 1:  # Easy
            return random.randint(1, 9), random.randint(1, 9)
        elif difficulty == 2:  # Moderate
            return random.randint(10, 99), random.randint(10, 99)
        elif difficulty == 3:  # Advanced
            return random.randint(1000, 9999), random.randint(1000, 9999)

    def DecideOpt(self):  # Function for randomly choosing between addition and subtraction
        return random.choice(['+','-'])

    def EvalAns(self, num1, num2, operation):  # Function for evaluating the answer based on the operation
        if operation == '+':
            return num1 + num2
        elif operation == '-':
            return num1 - num2

    def ChkAns(self):  # Function for checking if the answer is correct
        user_answer = self.AnsEntry.get()
        if user_answer.strip() == '':  # If no answer then asks for an answer
            messagebox.showerror('No Input', 'Please Enter an Answer.')
            return

        if user_answer.strip().lstrip('-').isdigit():  # If input is a digit or negative
            user_answer = int(user_answer.strip())  # Converts the input to integer
            self.Attempts += 1
            self.IsCorrect(user_answer)  # Checks if the answer is correct

        else:  # If it is anything but a number
            messagebox.showerror('Invalid Input', 'Please Enter a valid Number.') 

        if self.Attempts == 10:  # Ends the Quiz once it reaches 10
            self.DisplayResults()

    def IsCorrect(self, user_answer):  # Compares the user answer and the real answer
        if user_answer == self.CurAns:  # If correct
            if self.Retry:  # If there is a retry
                self.Score += 5  
            else:  # If not a retry
                self.Score += 10  
            self.DisplayNext()  # Move on the next question
            self.Retry = False  # Resets the retry flag for the next question
        else:  # If Wrong
            if not self.Retry:  # Gets a retry if not yet retried
                self.Retry = True
                self.Attempts -= 1 
                messagebox.showinfo('Wrong', 'You have one last chance')
            else:  # If second retry
                self.Score += 0  
                self.ShowAns()

    def ShowAns(self):  # Function to show the correct answer after failing the retry
        messagebox.showinfo('Still Wrong', f"The Correct Answer is: {self.CurAns}")
        self.DisplayNext()

    def DisplayResults(self):  # Function for displaying the result
        rank = self.RankCalc()
        result_message = f"Your Score is: {self.Score}/100\n Your Rank is: {rank}\nPlay again?"

        if messagebox.askyesno('Quiz Finished', result_message):  # Removes the widget and returns to the menu
            self.QuizFR.pack_forget()
            self.create_widgets()
        else:  # Quits the application
            self.main.quit()  

    def RankCalc(self):  # Function for labeling the rank based on the score
        if self.Score == 100:
            return 'S'
        elif self.Score >= 90:
            return 'A'
        elif self.Score >= 80:
            return 'B'
        elif self.Score >= 70:
            return 'C'
        else:
            return 'F'

main() #Calls the function
