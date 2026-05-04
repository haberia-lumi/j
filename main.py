from pyscript import display, document

# classmate class
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    # introduction string
    def introduce(self):
        return f"Hi! I'm {self.name} from section {self.section}, and my favorite subject is {self.favorite_subject}."

# list with 5 classmates
classmates_list = [
    Classmate("Luisa", "Emerald", "Mathematics"),
    Classmate("Sofia", "Ruby", "English"),
    Classmate("Sam", "Sapphire", "ICT"),
    Classmate("Alex", "Topaz", "Science"),
    Classmate("Lian", "Jade", "Philosophy")
]

# def for first button
def adding_classmate(e):
    #values from the input fields
    name_input = document.getElementById("classmate").value
    section_input = document.getElementById("section").value
    subject_input = document.getElementById("subject").value

    # check if fields aren't empty
    if name_input and section_input and subject_input:
        # creates new classmate to add to list
        new_classmate = Classmate(name_input, section_input, subject_input)
        # adds new value to list
        classmates_list.append(new_classmate)

        # successfully added message
        document.getElementById("successfuloutput").innerHTML = f"✅ Added {name_input} to the list!"
        
        # clear the input fields for the next entry
        document.getElementById("classmate").value = ""
        document.getElementById("section").value = ""
        document.getElementById("subject").value = ""
    else:
        # checks if input fields are empty
        document.getElementById("successfuloutput").innerHTML = "❌ Please fill out all fields."

# def for second button
def displaying_classmates(event):
    # clears the output area
    output_div = document.getElementById("finaloutput")

    output_div.innerHTML = "<h3>Students:</h3><hr>"
    
    # loop to display new classmate in previous list
    for student in classmates_list:
        display(student.introduce(), target="finaloutput", append=True)



# importing matplotlib and numpy attributes
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import numpy as np
import matplotlib.pyplot as plt

# prelimenary codes
plt.figure()
plt.plot([0,1], [0,1])
plt.close()

# list for days and absent
dayss = []
absent = []

# def for button
def adding_absences(e):

# to get values from inputs
    day_input = document.getElementById("days").value
# converting to integer
    absent_input = int(document.getElementById("absences").value)

# adding to given value
    dayss.append(day_input)
    absent.append(absent_input)

# converting number of absences to an array
    conv_absences = np.array(absent)

# plotting input values
    plt.clf()
    plt.plot(dayss, conv_absences, color = "#7fb097", marker = "o")
    plt.title("Attendance Tracker") 
    plt.ylabel("Number of Absences")
    plt.xlabel("Days of the Week")
    plt.grid(True)
    plt.show()



