import os
from tkinter import messagebox
import tkinter as tk
from expert_system import consultar_prolog

os.environ['TCL_LIBRARY'] = r'C:\Users\apiii\AppData\Local\Programs\Python\Python313\tcl\tcl8.6'
os.environ['TK_LIBRARY'] = r'C:\Users\apiii\AppData\Local\Programs\Python\Python313\tcl\tk8.6'

mapeamento_sintomas = {
    "resfriado": "resfriado",
    "dor de garganta": "dor_de_garganta",
    "tosse": "tosse",
    "dor de cabeça": "dor_de_cabeca",
    "febre": "febre",
    "cansaço": "cansaco"
}

def consultar_diagnostico():
    sintomas_selecionados = []

    if var_tosse.get():
        sintomas_selecionados.append("tosse")
    if var_febre.get():
        sintomas_selecionados.append("febre")
    if var_dor_garganta.get():
        sintomas_selecionados.append("dor_de_garganta")
    if var_dor_cabeca.get():
        sintomas_selecionados.append("dor_de_cabeca")
    if var_cansaco.get():
        sintomas_selecionados.append("cansaco")
    if var_resfriado.get():
        sintomas_selecionados.append("resfriado")

    sintomas_digitados = entry_sintomas.get().split(",")
    sintomas_digitados = [s.strip().lower() for s in sintomas_digitados if s.strip()]

    sintomas_digitados = [mapeamento_sintomas.get(s, s) for s in sintomas_digitados]

    sintomas_combinados = sintomas_selecionados + sintomas_digitados

    if not sintomas_combinados:
        messagebox.showwarning("Erro", "Selecione ou digite pelo menos um sintoma.")
        return

    try:
        resultado = consultar_prolog(sintomas_combinados)

        if not resultado:
            messagebox.showwarning("Diagnóstico", "Nenhuma doença correspondente encontrada.")
        else:
            messagebox.showinfo("Diagnóstico", resultado)
            doenca = resultado.split(":")[1].strip()
            sugestao = obter_sugestao(doenca)
            messagebox.showinfo("Sugestão", sugestao)

    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao consultar o diagnóstico: {str(e)}")

def obter_sugestao(doenca):
    sugestoes = {
        "gripe": "Para a gripe, descanse bastante, mantenha-se hidratado e procure um médico se os sintomas piorarem.",
        "resfriado": "Para o resfriado, beba líquidos quentes e descanse. Se os sintomas persistirem, consulte um médico.",
        "covid": "Para a COVID-19, é importante fazer um teste, isolar-se e procurar orientação médica.",
        "alergia": "Para alergias, evite os alérgenos conhecidos e considere o uso de medicamentos antialérgicos.",
        "estresse": "O estresse pode ser aliviado com técnicas de relaxamento, como meditação e exercício físico.",
        "sinusite": "Em caso de sinusite, inale vapor e procure um médico caso os sintomas persistam."
    }

    return sugestoes.get(doenca.lower(), "Consulte um médico para mais orientações.")

root = tk.Tk()
root.title("Sistema de Diagnóstico Farmácia")
root.geometry("600x600")
root.resizable(False, False)
root.configure(bg="#f5f5f5")

titulo_label = tk.Label(root, text="Sistema de Diagnóstico", font=("Helvetica", 16, "bold"), bg="#f5f5f5")
titulo_label.pack(pady=20)

explicacao_label = tk.Label(root,
                            text="Utilize a marcação ou digite os sintomas pelo texto, ou combine ambos.",
                            font=("Helvetica", 12, "italic"),
                            bg="#f5f5f5",
                            fg="#555555",
                            wraplength=500,
                            padx=10, pady=10)
explicacao_label.pack(pady=5)

var_tosse = tk.BooleanVar()
var_febre = tk.BooleanVar()
var_dor_garganta = tk.BooleanVar()
var_dor_cabeca = tk.BooleanVar()
var_cansaco = tk.BooleanVar()
var_resfriado = tk.BooleanVar()

tk.Checkbutton(root, text="Tosse", variable=var_tosse, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)
tk.Checkbutton(root, text="Febre", variable=var_febre, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)
tk.Checkbutton(root, text="Dor de Garganta", variable=var_dor_garganta, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)
tk.Checkbutton(root, text="Dor de Cabeça", variable=var_dor_cabeca, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)
tk.Checkbutton(root, text="Cansaço", variable=var_cansaco, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)
tk.Checkbutton(root, text="Resfriado", variable=var_resfriado, font=("Helvetica", 12), bg="#f5f5f5").pack(anchor="w", padx=30, pady=5)

instrucoes_label = tk.Label(root, 
                            text="Adicione sintomas por TEXTO separados por vírgula.", 
                            font=("Helvetica", 12, "bold"),
                            bg="#f5f5f5", 
                            fg="#000000", 
                            wraplength=500,  
                            padx=10, pady=10)
instrucoes_label.pack(pady=10)

entry_sintomas = tk.Entry(root, font=("Helvetica", 12), width=40)
entry_sintomas.pack(pady=10)

btn_consultar = tk.Button(root, text="Consultar Diagnóstico", command=consultar_diagnostico, font=("Helvetica", 14), bg="#4CAF50", fg="white", relief="raised", padx=20, pady=10)
btn_consultar.pack(pady=20)

root.mainloop()
