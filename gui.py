import tkinter as tk
from PIL import Image, ImageTk
from forward_checking import rezolva

DIM = 60               
SPATIU = 8 * DIM       
FUNDAL = "#fdf8fa"
ROZ = "#d9708f"
OBSTACOL = "#555555" 
VITEZA = 500 

solutii = []           
index = 0               
obstacole = set()        
pasi = []                
pas_curent = 0           
id_auto = None   

def deseneaza(solutie=None, domeniu=None):
    n = n_var.get()
    canvas.delete("all")

    start = (SPATIU - n * DIM) / 2

    for col in range(n):
        for rand in range(n):

            if (col + rand) % 2 == 0:
                culoare = "#f0e4ec"
            else:
                culoare = "#8d003b"
            if (col, rand) in obstacole:
                culoare = OBSTACOL
            x = start + col * DIM
            y = start + rand * DIM
            canvas.create_rectangle(x, y, x + DIM, y + DIM, fill=culoare, outline="")
            if (col, rand) in obstacole:
                canvas.create_text(x + DIM // 2, y + DIM // 2, text="X", fill="white", font=("Arial", 22, "bold"))

    if domeniu:
        for col in domeniu:
            if col in solutie:
                continue   
            for rand in range(n):
                if rand not in domeniu[col] and (col, rand) not in obstacole:
                    x = start + col * DIM + DIM // 2
                    y = start + rand * DIM + DIM // 2
                    canvas.create_oval(x - 9, y - 9, x + 9, y + 9, fill="#b39ddb", outline="#4a148c", width=2)
            if len(domeniu[col]) == 0:
                x = start + col * DIM
                canvas.create_rectangle(x + 2, start + 2, x + DIM - 2, start + n * DIM - 2, outline="red", width=4)

    if solutie:
        for col in solutie:
            rand = solutie[col]
            x = start + col * DIM + DIM / 2
            y = start + rand * DIM + DIM / 2
            canvas.create_image(x, y, image=imagine)


def reseteaza():
    global solutii, index, pasi, pas_curent
    solutii = []
    index = 0
    pasi = []
    pas_curent = 0
    mesaj.config(text="")
    deseneaza()

def calculeaza():
    global solutii, pasi
    if len(pasi) == 0:
        solutii, pasi = rezolva(n_var.get(), obstacole)



def apasa_rezolva():
    global index
    opreste_auto()
    calculeaza()

    if len(solutii) == 0:
        deseneaza()
        mesaj.config(text="Nu exista solutie.")
        return

    # afisam solutia curenta si trecem la urmatoarea
    deseneaza(solutii[index])
    mesaj.config(text="Solutia " + str(index + 1) + " din " + str(len(solutii)))
    index = index + 1
    if index == len(solutii):
        index = 0

def apasa_pas():
    global pas_curent
    calculeaza()

    # am ajuns la final: spunem ce a iesit, iar la urmatoarea apasare o luam de la capat
    if pas_curent == len(pasi):
        if len(solutii) == 0:
            mesaj.config(text="Gata, am incercat tot: nu exista solutie.")
        else:
            mesaj.config(text="Gata, am parcurs toti pasii. Solutii gasite: " + str(len(solutii)))
        pas_curent = 0
        return

    solutie, domeniu, text = pasi[pas_curent]
    deseneaza(solutie, domeniu)
    mesaj.config(text="Pasul " + str(pas_curent + 1) + " din " + str(len(pasi)) + ": " + text)
    pas_curent = pas_curent + 1


def pas_automat():
    global id_auto
    apasa_pas()
    if pas_curent == 0:
        id_auto = None
        buton_auto.config(text="Auto")
    else:
        buton_auto.config(text="Pauza")
        id_auto = fereastra.after(VITEZA, pas_automat)


def opreste_auto():
    global id_auto
    if id_auto is not None:
        fereastra.after_cancel(id_auto)
        id_auto = None
    buton_auto.config(text="Auto")


def apasa_auto():
    if id_auto is None:
        pas_automat()
    else:
        opreste_auto()


def click_tabla(event):
    n = n_var.get()
    start = (SPATIU - n * DIM) // 2
    col = (event.x - start) // DIM
    rand = (event.y - start) // DIM
    if col < 0 or col >= n or rand < 0 or rand >= n:
        return   

    if (col, rand) in obstacole:
        obstacole.remove((col, rand))
    else:
        obstacole.add((col, rand))
    reseteaza()


def sterge_obstacole():
    obstacole.clear()
    reseteaza()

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

jos = tk.Frame(fereastra, bg=FUNDAL)
jos.pack(pady=5)

tk.Button(jos, text="Pas cu pas", command=apasa_pas, bg=ROZ, fg="white").pack(side=tk.LEFT, padx=4)
buton_auto = tk.Button(jos, text="Auto", command=apasa_auto, bg=ROZ, fg="white", width=6)
buton_auto.pack(side=tk.LEFT, padx=4)
tk.Button(jos, text="Sterge obstacolele", command=sterge_obstacole).pack(side=tk.LEFT, padx=4)

tk.Label(fereastra, text="Click pe o casuta pentru a pune sau scoate un obstacol.",
         bg=FUNDAL, font=("Georgia", 10, "italic")).pack()

canvas = tk.Canvas(fereastra, width=SPATIU, height=SPATIU, bg=FUNDAL, highlightthickness=0)
canvas.pack(pady=10)
canvas.bind("<Button-1>", click_tabla)

mesaj = tk.Label(fereastra, text="", bg=FUNDAL, fg=ROZ, font=("Georgia", 12))
mesaj.pack()

deseneaza()
fereastra.mainloop()