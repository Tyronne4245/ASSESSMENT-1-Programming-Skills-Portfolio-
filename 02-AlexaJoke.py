import tkinter as tk
import random

main = tk.Tk()  # Main Window Settings
main.title('Exercise 2: Alexa Jokes')
main.geometry('500x400')

TextWidget = tk.Text(main, height=15, width=60)  # Text Widget for Output
TextWidget.pack(pady=10)

UserEntry = tk.Entry(main, width=50)  # Entry widget for user input
UserEntry.pack(pady=10)

TextWidget.insert(tk.END, 'Alexa: Hello There! I am Alexa. Do you want to hear a joke?\n\n')  # First Text
JokeProgress = False  #Joke Progress tracker

def LoadJoke(Filename): #Function to retrieving data from file
    Jokes = []  # Empty list as placeholder for the Jokes
    try: #For exception handling
        with open(Filename, 'r', encoding='utf-8') as f:  # Reads the Joke File
            for line in f:
                if '?' in line:
                    Setup, Punchline = line.strip().split('?', 1)  # Splits a line into two parts, Setup/Punchline
                    Jokes.append((Setup.strip() + '?', Punchline.strip()))
    except FileNotFoundError:
        print('File not Found')
    if not Jokes:
        print('There are no jokes.')
    return Jokes

def TellJoke(Jokes, TextWidget):  # Function for telling the joke
    global JokeProgress  # Accesses the global flag

    JokeProgress = True  # Shows that the joke is in progress
    Setup, Punchline = random.choice(Jokes)
    
    FirstWrd = Setup.split()[0].lower()  # Gets the first word from the setup

    TextWidget.insert(tk.END, f"Alexa: {Setup}\n\n")  # Shows the joke in the Text Widget
    TextWidget.insert(tk.END, f"You: (I should type '{FirstWrd}' if I want to see the punchline and press enter.)\n\n")  # Guidance

    def reveal_punchline(event=None):  # Function where you input a particular word to get the Punchline
        global JokeProgress  # Accesses the global flag
        UserInp = UserEntry.get().strip().lower()  # Retrieves an Input
        if FirstWrd in UserInp:  # Condition where if input has the word, then the process continues
            TextWidget.insert(tk.END, f"Alexa: {Punchline}\n\n")
            TextWidget.insert(tk.END, f"You: (If I want another joke, I should ask and press the submit button)\n\n")
            JokeProgress = False  # End the joke flow
        else:
            TextWidget.insert(tk.END, f"Alexa: I'm sorry but I don't understand.\n\nYou: (I should type '{FirstWrd}' if I want to see the punchline and press enter.)\n\n ")
        UserEntry.delete(0, tk.END)

    UserEntry.bind("<Return>", reveal_punchline) #Uses the enter key for the joke

def QuitCommand():  # Function for quitting the application
    main.quit()

def InputCommands(event=None):  # Function for Keywords Input
    global JokeProgress  # Accesses the global flag
    if JokeProgress:
        return  # Prevents commands while a joke is being held

    UserInp = UserEntry.get().strip().lower()
    ComKey = ['tell', 'joke', 'yes', 'y']  # Command keywords for asking a joke, quitting, and retrying
    ExKey = ['no', 'n', 'quit'] 
    JokeRetry = ['another', 'one', 'more', 'again']

    if any(word in UserInp for word in JokeRetry):  # Processes the retry commands
        TextWidget.delete(1.0, tk.END)  # Clears the Text Widget
        TellJoke(Jokes, TextWidget)  # Tells another Joke
    elif any(word in UserInp for word in ComKey):  # Processes the 'asking joke' command
        TextWidget.delete(1.0, tk.END)  
        TellJoke(Jokes, TextWidget)
    elif any(word in UserInp for word in ExKey):  # Processes the Exit command
        TextWidget.insert(tk.END, 'Alexa: See you later! If you want to hear a joke, just ask me again.\n\n')
        QuitCommand()  # Calls the function that quits the application
    else:  # Anything that isn’t there
        TextWidget.insert(tk.END, "Alexa: I'm sorry I don't understand your command.\n\n")
    UserEntry.delete(0, tk.END)  

SubmitCommandButton = tk.Button(main, text='Submit', width=20, command=InputCommands)  # Buttons for submitting and quitting
SubmitCommandButton.pack(pady=5)
QuitCommandButton = tk.Button(main, text='Quit', width=20, command=QuitCommand)
QuitCommandButton.pack(pady=5)

Jokes = LoadJoke('randomJokes.txt')  # Calls the function to read the txt.file
main.mainloop()
