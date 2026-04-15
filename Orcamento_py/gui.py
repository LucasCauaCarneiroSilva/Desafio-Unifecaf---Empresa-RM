import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from models import Apartamento, Casa, Estudio
from budget import Orcamento

class AplicacaoOrcamento:
    def __init__(self, root):
        self.root = root
        self.root.title("Imobiliária R.M - Orçamento de Aluguel")
        self.root.geometry("550x500")
        self.root.resizable(False, False)

        self.propriedade_atual = None
        self.orcamento_atual = None

        self.criar_widgets()

    def criar_widgets(self):
        # Título
        ttk.Label(self.root, text="Gerador de Orçamento de Aluguel",
                  font=("Arial", 16, "bold")).pack(pady=10)

        # Frame para seleção do tipo de imóvel
        frame_tipo = ttk.LabelFrame(self.root, text="Tipo de Imóvel", padding=10)
        frame_tipo.pack(fill="x", padx=20, pady=5)

        ttk.Label(frame_tipo, text="Selecione:").grid(row=0, column=0, sticky="w")
        self.tipo_var = tk.StringVar()
        self.combo_tipo = ttk.Combobox(frame_tipo, textvariable=self.tipo_var,
                                       values=["Apartamento", "Casa", "Estúdio"],
                                       state="readonly", width=20)
        self.combo_tipo.grid(row=0, column=1, padx=10, pady=5)
        self.combo_tipo.bind("<<ComboboxSelected>>", self.atualizar_campos)

        # Frame dinâmico para parâmetros específicos
        self.frame_param = ttk.LabelFrame(self.root, text="Características", padding=10)
        self.frame_param.pack(fill="x", padx=20, pady=5)

        # Frame para parcelamento do contrato
        frame_contrato = ttk.LabelFrame(self.root, text="Contrato", padding=10)
        frame_contrato.pack(fill="x", padx=20, pady=5)

        ttk.Label(frame_contrato, text=f"Parcelas (1 a {Orcamento.MAX_PARCELAS_CONTRATO}):").grid(row=0, column=0, sticky="w")
        self.parcelas_var = tk.IntVar(value=1)
        self.spin_parcelas = ttk.Spinbox(frame_contrato, from_=1, to=Orcamento.MAX_PARCELAS_CONTRATO,
                                         textvariable=self.parcelas_var, width=5)
        self.spin_parcelas.grid(row=0, column=1, padx=10, pady=5, sticky="w")

        # Botões de ação
        frame_botoes = ttk.Frame(self.root)
        frame_botoes.pack(pady=15)

        ttk.Button(frame_botoes, text="Calcular Orçamento", command=self.calcular).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Gerar CSV", command=self.gerar_csv).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Limpar", command=self.limpar).pack(side="left", padx=5)

        # Área de exibição do resultado
        self.texto_resultado = tk.Text(self.root, height=10, width=60, state="disabled", relief="sunken", borderwidth=2)
        self.texto_resultado.pack(padx=20, pady=10, fill="both", expand=True)

        # Rodapé com regras
        self.label_regras = ttk.Label(self.root, text="", justify="left")
        self.label_regras.pack(pady=5)

        # Inicializar campos vazios
        self.atualizar_campos()

    def atualizar_campos(self, event=None):
        """Recria os campos de entrada conforme o tipo selecionado."""
        for widget in self.frame_param.winfo_children():
            widget.destroy()

        tipo = self.tipo_var.get()
        if tipo == "Apartamento":
            self.criar_campos_apartamento()
            self.propriedade_atual = Apartamento()
        elif tipo == "Casa":
            self.criar_campos_casa()
            self.propriedade_atual = Casa()
        elif tipo == "Estúdio":
            self.criar_campos_estudio()
            self.propriedade_atual = Estudio()
        else:
            self.propriedade_atual = None

        if self.propriedade_atual:
            self.label_regras.config(text="Regras:\n" + self.propriedade_atual.descricao_regras())
        else:
            self.label_regras.config(text="")

    def criar_campos_apartamento(self):
        ttk.Label(self.frame_param, text="Número de quartos (1 ou 2):").grid(row=0, column=0, sticky="w", pady=2)
        self.quartos_var = tk.IntVar(value=1)
        ttk.Spinbox(self.frame_param, from_=1, to=2, textvariable=self.quartos_var, width=5).grid(row=0, column=1, pady=2)

        self.garagem_var = tk.BooleanVar()
        ttk.Checkbutton(self.frame_param, text="Possui vaga de garagem", variable=self.garagem_var).grid(row=1, column=0, columnspan=2, sticky="w", pady=2)

        self.criancas_var = tk.BooleanVar(value=True)  # Padrão: há crianças
        ttk.Checkbutton(self.frame_param, text="Há crianças residindo", variable=self.criancas_var).grid(row=2, column=0, columnspan=2, sticky="w", pady=2)

    def criar_campos_casa(self):
        ttk.Label(self.frame_param, text="Número de quartos (1 ou 2):").grid(row=0, column=0, sticky="w", pady=2)
        self.quartos_var = tk.IntVar(value=1)
        ttk.Spinbox(self.frame_param, from_=1, to=2, textvariable=self.quartos_var, width=5).grid(row=0, column=1, pady=2)

        self.garagem_var = tk.BooleanVar()
        ttk.Checkbutton(self.frame_param, text="Possui vaga de garagem", variable=self.garagem_var).grid(row=1, column=0, columnspan=2, sticky="w", pady=2)

    def criar_campos_estudio(self):
        ttk.Label(self.frame_param, text="Número de vagas de estacionamento:").grid(row=0, column=0, sticky="w", pady=2)
        self.vagas_var = tk.IntVar(value=0)
        ttk.Spinbox(self.frame_param, from_=0, to=10, textvariable=self.vagas_var, width=5).grid(row=0, column=1, pady=2)

    def calcular(self):
        """Realiza o cálculo do orçamento e exibe o resultado."""
        if not self.propriedade_atual:
            messagebox.showwarning("Aviso", "Selecione um tipo de imóvel.")
            return

        try:
            tipo = self.tipo_var.get()
            if tipo == "Apartamento":
                kwargs = {
                    "quartos": self.quartos_var.get(),
                    "garagem": self.garagem_var.get(),
                    "tem_criancas": self.criancas_var.get()
                }
            elif tipo == "Casa":
                kwargs = {
                    "quartos": self.quartos_var.get(),
                    "garagem": self.garagem_var.get()
                }
            elif tipo == "Estúdio":
                kwargs = {"vagas": self.vagas_var.get()}
            else:
                raise ValueError("Tipo não reconhecido.")

            self.orcamento_atual = Orcamento(self.propriedade_atual, **kwargs)
            parcelas = self.parcelas_var.get()
            resumo = self.orcamento_atual.resumo_texto(parcelas)

            self.texto_resultado.config(state="normal")
            self.texto_resultado.delete(1.0, tk.END)
            self.texto_resultado.insert(tk.END, resumo)
            self.texto_resultado.config(state="disabled")

        except ValueError as e:
            messagebox.showerror("Erro de validação", str(e))
        except Exception as e:
            messagebox.showerror("Erro inesperado", f"Ocorreu um erro: {e}")

    def gerar_csv(self):
        """Gera arquivo CSV com 12 parcelas do aluguel."""
        if not self.orcamento_atual:
            messagebox.showwarning("Aviso", "Calcule o orçamento primeiro.")
            return

        caminho = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Arquivo CSV", "*.csv"), ("Todos os arquivos", "*.*")],
            initialfile="parcelas_aluguel.csv"
        )
        if caminho:
            try:
                arquivo = self.orcamento_atual.gerar_csv_12_parcelas(caminho)
                messagebox.showinfo("Sucesso", f"Arquivo gerado:\n{arquivo}")
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível gerar o CSV:\n{e}")

    def limpar(self):
        """Limpa todos os campos e o resultado."""
        self.tipo_var.set("")
        self.atualizar_campos()
        self.parcelas_var.set(1)
        self.texto_resultado.config(state="normal")
        self.texto_resultado.delete(1.0, tk.END)
        self.texto_resultado.config(state="disabled")
        self.orcamento_atual = None
        self.label_regras.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacaoOrcamento(root)
    root.mainloop()