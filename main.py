from pyscript import display, document
import numpy as np
import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
import matplotlib.pyplot as plt


days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
values = np.array([0, 0, 0, 0, 0])

def add_data(e):
    day = document.getElementById("day").value
    absence = int(document.getElementById("absences").value)

    index = list(days).index(day)
    values[index] = absence

    display("Successfully Submitted", target="out", append=False)

def show_graph(e):
    plt.figure()
    plt.plot(days, values, marker='o')

    plt.title("Weekly Attendance (Absences)")
    plt.xlabel("Days")
    plt.ylabel("Absences")

    display(plt, target="out",)