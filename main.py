# computing values with tuples
from pyscript import display, document  # type: ignore

def getting_genaverage(e):

    first_name = document.getElementById('fname').value
    last_name = document.getElementById('lname').value

    subject1 = float(document.getElementById('eng').value)
    subject2 = float(document.getElementById('mathymatiks').value)
    subject3 = float(document.getElementById('sci').value)
    subject4 = float(document.getElementById('socsci').value)
    subject5 = float(document.getElementById('lang').value)
    subject6 = float(document.getElementById('fil').value)

    number_of_days = [5, 5, 5, 3, 3, 3]
    subjects = ['English', 'Math', 'Science', 'Social Studies', 'Foreign Languages', 'Filipino']

    total_hours = sum(number_of_days)

    weighted_final = (subject1) + (subject2) + (subject3) + (subject4) + (subject5) + (subject6)
    

    display(f"Your total weighted average is {weighted_final}", target="output")