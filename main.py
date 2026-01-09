from pyscript import document, display


def average_finder(e): # we put e for event handling
    num1= float(document.getElementById("input1").value)
    num2= float(document.getElementById("input2").value)

    average = (num1 + num2) / divisor
    message = "✅YUN OH! Pumasa nga! Angas mo nmn g" if average >= 75 else "❌Awit... Next time na lng bawi" #displays the passed and failed message
    display(f"Average: {average:.2f} - {message}", target="output")     #displays everything


divisor = 2 #divisor for getting the average of the two scores
