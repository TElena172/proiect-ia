import tkinter as tk
from PIL import Image, ImageTk
from forward_checking import rezolva

DIM = 60               
SPATIU = 8 * DIM       
FUNDAL = "#fdf8fa"
ROZ = "#d9708f"

solutii = []           
index = 0               


def deseneaza(solutie=None):
    n = n_var.get()
    canvas.delete("all")

    start = (SPATIU - n * DIM) / 2

    for col in range(n):
        for rand in range(n):

            if (col + rand) % 2 == 0:
                culoare = "#f0e4ec"
            else:
                culoare = "#8d003b"
            x = start + col * DIM
            y = start + rand * DIM
            canvas.create_rectangle(x, y, x + DIM, y + DIM, fill=culoare, outline="")

    if solutie:
        for col in solutie:
            rand = solutie[col]
            x = start + col * DIM + DIM / 2
            y = start + rand * DIM + DIM / 2
            canvas.create_image(x, y, image=imagine)


def reseteaza():
    global solutii, index
    solutii = []
    index = 0
    mesaj.config(text="")
    deseneaza()


def apasa_rezolva():
    global solutii, index

    if len(solutii) == 0:
        solutii = rezolva(n_var.get())
        index = 0

    if len(solutii) == 0:
        deseneaza()
        mesaj.config(text="Nu exista solutie!!")
        return

    deseneaza(solutii[index])
    mesaj.config(text="Solutia " + str(index + 1) + " din " + str(len(solutii)))
    index = index + 1
    if index == len(solutii):
        index = 0


fereastra = tk.Tk()
poza = Image.open("coroana.png").resize((40, 40))
imagine = ImageTk.PhotoImage(poza)
fereastra.title("N-Regine - Forward Checking")
fereastra.config(bg=FUNDAL)
fereastra.geometry("560x680")
fereastra.resizable(False, False)

titlu = tk.Label(fereastra, text="🜲 N-regine 🜲", bg=FUNDAL, fg=ROZ, font=("Georgia", 18, "bold"))
titlu.pack(pady=10)

sus = tk.Frame(fereastra, bg=FUNDAL)
sus.pack(pady=5)

tk.Label(sus, text="N:", bg=FUNDAL, font=("Georgia", 12)).pack(side=tk.LEFT)
n_var = tk.IntVar(value=8)
tk.Spinbox(sus, from_=4, to=8, width=4, textvariable=n_var, command=reseteaza).pack(side=tk.LEFT, padx=8)
tk.Button(sus, text="Rezolva", command=apasa_rezolva, bg=ROZ, fg="white").pack(side=tk.LEFT)

canvas = tk.Canvas(fereastra, width=SPATIU, height=SPATIU, bg=FUNDAL, highlightthickness=0)
canvas.pack(pady=10)

mesaj = tk.Label(fereastra, text="", bg=FUNDAL, fg=ROZ, font=("Georgia", 12))
mesaj.pack()

deseneaza()
fereastra.mainloop()