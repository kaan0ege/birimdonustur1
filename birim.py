import tkinter as tk
def donustur():
    derece=float(metin1.get())
    fahrenheit =((derece/100)*180)+32
    metin2.insert(0, fahrenheit)

def donustur1():
    f= float(metin1.get())
    derece = ((f-32)*(5/9))
    metin2.insert(0, derece)
ekran=tk.Tk()
ekran.geometry("600x600")
ekran.config(bg="purple")
ekran.title("Birim Dönüştürücü 94.3")
etiket1=tk.Label(text="Dönüştürülecek Değer:")
etiket1.pack(padx=10,pady=1)
metin1=tk.Entry(ekran)
metin1.pack(padx=10,pady=1)


metin2=tk.Entry(ekran)
metin2.pack(padx=10,pady=1)

buton1=tk.Button(ekran,text="C-F Dönüştür", command=lambda:donustur())
buton1.config(bg="green")
buton1.pack()
buton2=tk.Button(ekran,text="F-C Dönüştür", command=lambda:donustur1())
buton2.config(bg="yellow")
buton2.pack()






ekran.mainloop()


