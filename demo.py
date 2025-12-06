import tkinter as tk

app = tk.Tk()
app.title("Grade Calculator")
app.geometry("400x300")

tk.Label(app, text="Student Name:").pack()
name_entry = tk.Entry(app)
name_entry.pack()

tk.Label(app, text="Subject Mark 1:").pack()
m1 = tk.Entry(app)
m1.pack()

tk.Label(app, text="Subject Mark 2:").pack()
m2 = tk.Entry(app)
m2.pack()

tk.Label(app, text="Subject Mark 3:").pack()
m3 = tk.Entry(app)
m3.pack()

tk.Label(app, text="Subject Mark 4:").pack()
m4 = tk.Entry(app)
m4.pack()

tk.Label(app, text="Subject Mark 5:").pack()
m5 = tk.Entry(app)
m5.pack()

def calculator_grade():
    mark1 = int(m1.get())
    mark2 = int(m2.get())
    mark3 = int(m3.get())
    mark4 = int(m4.get())
    mark5 = int(m5.get())

    total = mark1 + mark2 + mark3 + mark4 + mark5
    avg = total / 5

    if avg == 100:
        grade = "O Grade"
    elif 90 <= avg < 100:
        grade = "A+ Grade"
    elif 80 <= avg < 90:
        grade = "A Grade"
    elif 70 <= avg < 80:
        grade = "B+ Grade"
    elif 60 <= avg < 70:
        grade = "B Grade"
    elif 50 <= avg < 60:
        grade = "C Grade"
    else:
        grade = "Fail"

    tk.Label(app, text=f"Total: {total}/500").pack()
    tk.Label(app, text=f"Average: {avg:.2f}/100").pack()
    tk.Label(app, text=f"Grade: {grade}").pack()

tk.Button(app, text="Calculate", command=calculator_grade).pack()

app.mainloop()
