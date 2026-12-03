import customtkinter as ctk
from tkinter import PhotoImage
from PIL import Image

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

janela = ctk.CTk()
janela.geometry("700x400")
janela.title("Entre com seu usuário e senha")

icone = PhotoImage(file="simbol.png")
janela.iconphoto(True, icone)
janela.resizable(False, False)

# Imagem da esquerda
img = ctk.CTkImage(light_image=Image.open("logo.png"), dark_image=Image.open("logo.png"), size=(300, 300))
label_img = ctk.CTkLabel(master=janela, image=img, text="")
label_img.place(x=5, y=65)

label_tt = ctk.CTkLabel(master=janela, text="Entre com seu login e senha", font=("Roboto", 24), text_color="#00B0F0")
label_tt.place(x=30, y=10)

# Frame da direita
frame = ctk.CTkFrame(master=janela, width=350, height=396)
frame.pack(side="right")

# Título
label = ctk.CTkLabel(master=frame, text="Acesso Restrito!", font=("Roboto", 20), text_color="white")
label.place(x=25, y=20)

# --- CAMPO 1: USUÁRIO ---
entry1 = ctk.CTkEntry(
    master=frame, 
    placeholder_text="Digite seu usuário", 
    width=300, 
    font=("Roboto", 15)
)
entry1.place(x=25, y=105)

label1 = ctk.CTkLabel(master=frame, text="*O campo usuário é obrigatório", font=("Roboto", 12), text_color="green")
label1.place(x=25, y=135)

# --- CAMPO 2: SENHA (valores de Y aumentados) ---
entry2 = ctk.CTkEntry(
    master=frame, 
    placeholder_text="Digite sua senha", 
    width=300, 
    font=("Roboto", 15),
    show="*"  # Oculta os caracteres digitados na senha
)
entry2.place(x=25, y=175)

label2 = ctk.CTkLabel(master=frame, text="*O campo senha é obrigatório", font=("Roboto", 12), text_color="green")
label2.place(x=25, y=205)

chekbox = ctk.CTkCheckBox(master=frame, text="Lembrar-me" ).place(x=25, y=255) 

button = ctk.CTkButton(master=frame, text="LOGIN", width=300).place(x=25, y=325)
janela.mainloop()