
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import qrcode
from PIL import Image, ImageTk


# Cores
FUNDO = "#1B2233"
PAINEL = "#252E40"
AZUL = "#35BDF5"
TEXTO = "#E8EDF5"

qr_atual = None
imagem_preview = None


# Janela principal
tela = tk.Tk()
tela.title("Python Tools - QR Code Generator")
tela.geometry("800x500")
tela.resizable(False, False)
tela.configure(bg=FUNDO)


# Cabeçalho
cabecalho = tk.Frame(tela, bg=FUNDO)
cabecalho.pack(fill="x", padx=25, pady=20)

titulo = tk.Label(
    cabecalho,
    text="▦  QR Code Generator",
    font=("Arial", 22),
    bg=FUNDO,
    fg=TEXTO
)
titulo.pack(anchor="w")


# Área principal
principal = tk.Frame(tela, bg=FUNDO)
principal.pack(fill="both", expand=True, padx=25, pady=5)

# Visualização do QR Code
area_preview = tk.Frame(
    principal,
    bg="white",
    width=300,
    height=300
)
area_preview.pack(side="left", padx=(0, 35))
area_preview.pack_propagate(False)

preview = tk.Label(area_preview, bg="white")
preview.pack(expand=True)


# Configurações
config = tk.Frame(principal, bg=FUNDO)
config.pack(side="left", fill="both", expand=True)

tk.Label(
    config,
    text="URL",
    font=("Arial", 11),
    bg=FUNDO,
    fg=TEXTO
).pack(anchor="w", pady=(5, 8))

conteudo = tk.Entry(
    config,
    font=("Arial", 12),
    bg=PAINEL,
    fg=TEXTO,
    insertbackground="white",
    relief="flat"
)
conteudo.pack(fill="x", ipady=10)


tk.Label(
    config,
    text="Formato",
    font=("Arial", 11),
    bg=FUNDO,
    fg=TEXTO
).pack(anchor="w", pady=(20, 8))

formato = ttk.Combobox(
    config,
    values=["PNG", "JPG", "BMP"],
    state="readonly"
)
formato.set("PNG")
formato.pack(fill="x", ipady=5)


tk.Label(
    config,
    text="Tamanho",
    font=("Arial", 11),
    bg=FUNDO,
    fg=TEXTO
).pack(anchor="w", pady=(20, 8))

tamanho = ttk.Combobox(
    config,
    values=["Pequeno", "Médio", "Grande"],
    state="readonly"
)
tamanho.set("Médio")
tamanho.pack(fill="x", ipady=5)


# Opção de margem
margem = tk.BooleanVar(value=True)

tk.Checkbutton(
    config,
    text="Permitir margem",
    variable=margem,
    bg=FUNDO,
    fg=TEXTO,
    selectcolor=PAINEL,
    activebackground=FUNDO,
    activeforeground=TEXTO
).pack(anchor="w", pady=20)



# Eventos
conteudo.bind("<KeyRelease>", gerar_qrcode)
tamanho.bind("<<ComboboxSelected>>", gerar_qrcode)

margem.trace_add("write", lambda *args: gerar_qrcode())


# Botão salvar
botao = tk.Button(
    config,
    text="Salvar imagem",
    command=salvar_qrcode,
    bg=AZUL,
    fg="#102033",
    font=("Arial", 12, "bold"),
    relief="flat",
    cursor="hand2",
    activebackground="#65CEFA"
)
botao.pack(fill="x", ipady=10, pady=(10, 0))


# Iniciar
tela.mainloop()
