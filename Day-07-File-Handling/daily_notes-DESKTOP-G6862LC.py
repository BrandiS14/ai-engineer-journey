note = input("Enter today's note: ")

with open("daily_notes.txt", "w") as file:
    file.write(note)
print("Note saved successfully. ")