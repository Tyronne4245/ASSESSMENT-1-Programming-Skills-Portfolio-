import tkinter as tk
from tkinter import ttk

main = tk.Tk()
main.title('Student Manager')
main.geometry('600x400')
main.config(bg='white')

def LoadData():  # Function to load student data from txt file
    students = []  # Empty List as Placeholder for student information
    with open('studentMarks.txt', 'r') as file:  # Reads the Student File
        num_students = int(file.readline().strip())
        for line in file:
            data = line.strip().split(',')  # Splits the line into 4 parts and distributes it into variables
            StudentID = int(data[0])  
            name = data[1] 
            CourseworkMark = list(map(int, data[2:5]))  
            ExamMark = int(data[5])  
            student = Student(StudentID, name, CourseworkMark, ExamMark)
            students.append(student)
    return students

def ShowOutput(output_text):  # Shows the Output in the widget
    OutputBox.delete(1.0, tk.END)  # Clears entire text
    OutputBox.insert(tk.END, output_text)  # Insert new text

def ViewAll(students):  # Function to show all the values of all students
    all_records = "\n\n".join(str(student) for student in students)
    avg_percentage = sum(student.percentage for student in students) / len(students)
    result = f"All Student Records:\n\n{all_records}\n\nTotal Students: {len(students)}\nAverage Percentage: {avg_percentage:.2f}%"
    ShowOutput(result)

def ViewIndiv(students, StudSelect):  # Function to get the values of a particular student
    student_name = StudSelect.get()  # Get the selected student name from the dropdown
    student = next((s for s in students if s.name == student_name), None)
    if student:
        ShowOutput(str(student))

def ShowHighScore(students):  # Function to get the student with the highest score
    highest_student = max(students, key=lambda s: s.TotalMarks)
    ShowOutput(f"Highest Scorer - {highest_student.name}\n\n{str(highest_student)}")

def ShowLowScore(students):  # Function to get the student with the lowest score
    lowest_student = min(students, key=lambda s: s.TotalMarks)
    ShowOutput(f"Lowest Scorer - {lowest_student.name}\n\n{str(lowest_student)}")

class Student:
    def __init__(self, StudentID, name, CourseworkMark, ExamMark):  # Function for setting up the object
        self.StudentID = StudentID  # Makes StudentID as an attribute
        self.name = name  # Makes name as an attribute
        self.CourseworkMark = CourseworkMark  # Makes CourseworkMark as an attribute
        self.ExamMark = ExamMark  # Makes ExamMark as an attribute
        self.TotalMarks = sum(CourseworkMark) + ExamMark  # Adds the sum of the two previous and take it as an attribute
        self.percentage = (self.TotalMarks / 160) * 100  # Gets the percentage and take it as an attribute
        self.grade = self.calculate_grade()  # Calculates the grade and take it as an attribute

    def calculate_grade(self):  # Function for grade based on percentage
        if self.percentage >= 90:
            return 'A'
        elif self.percentage >= 80:
            return 'B'
        elif self.percentage >= 70:
            return 'C'
        else:
            return 'F'

    def __str__(self):  # Function to define object as string
        coursework_total = sum(self.CourseworkMark)  # Adds up all the values in Coursework Mark
        return f"{self.name}\nStudent ID: {self.StudentID}\nCoursework Marks: {coursework_total}/60\nExam Mark: {self.ExamMark}/100\nTotal Marks: {self.TotalMarks}/160\nPercentage: {self.percentage:.2f}%\nGrade: {self.grade}"

def Tkinter():  # Function for setting up Tkinters GUI
    title_label = tk.Label(main, text='Student Manager', font=('Roboto', 24), bg='White', fg='Black')
    title_label.place(x=170, y=20)

    global OutputBox  # To make the OutputBox usable for other functions
    OutputBoxFR = tk.Frame(main, bd=2, relief='solid')  # Setting up the OutputBox where the results will show
    OutputBoxFR.place(x=50, y=200, width=500, height=150)
    OutputBox = tk.Text(OutputBoxFR, height=10, width=70)
    OutputBox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    students = LoadData()

    StudSelect = ttk.Combobox(main, width=15)  # Combobox for Student List
    StudSelect.place(x=290, y=150)
    StudName = [student.name for student in students]
    StudSelect['values'] = StudName  # To get the names for the combobox

    def ViewAllShow():
        ViewAll(students)

    def HighScoreShow():
        ShowHighScore(students)

    def LowScoreShow():
        ShowLowScore(students)

    def ViewIndivShow():
        ViewIndiv(students, StudSelect)

    view_all_button = tk.Button(main, text='View All Student Records', width=20, command=ViewAllShow)  # Button for Viewing all Students
    view_all_button.place(x=50, y=100)

    highest_score_button = tk.Button(main, text='Show Highest Score', width=20, command=HighScoreShow)  # Button for showing the highest scorer
    highest_score_button.place(x=225, y=100)

    lowest_score_button = tk.Button(main, text='Show Lowest Score', width=20, command=LowScoreShow)  # Button for showing the lowest Scorer
    lowest_score_button.place(x=400, y=100)

    student_label = tk.Label(main, text='View Individual Student Record:', font=('Roboto', 12), bg='White') 
    student_label.place(x=50, y=150)

    view_record_button = tk.Button(main, text='View Record', width=15, command=ViewIndivShow)  # Button for viewing record of a student in combobox
    view_record_button.place(x=425, y=150)



Tkinter() #Calls the Function
main.mainloop()
