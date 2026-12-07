import tkinter as tk
from tkinter import messagebox, ttk


class AcademiaApp:
        def __init__(self, root):
                self.root = root
                self.root.title("RGM Fitness - Portal do Aluno")
                self.root.geometry("650x580")
                self.root.configure(bg="#f4f6f9")

                # Banco de dados em memória para armazenar os alunos
                self.alunos = {}
                
                # Estilo
                style = ttk.Style()
                style.theme_use("clam")
                style.configure("TNotebook", background="#f4f6f9", borderwidth=0)
                style.configure(
                    "TNotebook.Tab", font=("Arial", 11, "bold"), padding=[15, 8]
                )
                style.configure("TFrame", background="#ffffff")

                # Cabeçalho do site
                header = tk.Frame(self.root, bg="#1e272e", height=70)
                header.pack(fill="x")
                tk.Label(
                    header,
                    text="RGM FITNESS",
                    font=("Arial", 18, "bold"),
                    bg="#1e272e",
                    fg="#ff30b0cc",
                ).pack(pady=15)

                # Sistema de Abas (Navegação do Site)
                self.notebook = ttk.Notebook(self.root)
                self.notebook.pack(expand=True, fill="both", padx=15, pady=15)

                # Criando as 3 páginas
                self.tab_inicio = ttk.Frame(self.notebook)
                self.tab_inscricao = ttk.Frame(self.notebook)
                self.tab_desmatricula = ttk.Frame(self.notebook)

                self.notebook.add(self.tab_inicio, text="Início")
                self.notebook.add(self.tab_inscricao, text="Inscrição & Plano Treino")
                self.notebook.add(self.tab_desmatricula, text="Desmatrícula")

                # Construindo o conteúdo de cada aba
                self.construir_aba_inicio()
                self.construir_aba_inscricao()
                self.construir_aba_desmatricula()

    # ABA 1: INÍCIO (Informações da Academia)
        def construir_aba_inicio(self):
            frame = tk.Frame(self.tab_inicio, bg="#ffffff", padx=30, pady=30)
            frame.pack(expand=True, fill="both")

            tk.Label(
                frame,
                text="Bem-vindo à RGM Fitness!",
                font=("Arial", 18, "bold"),
                bg="#ffffff",
                fg="#1e272e",
            ).pack(anchor="w", pady=(0, 15))

            sobre = (
                "Transforme sua saúde e alcance seus objetivos conosco. Contamos com "
                "equipamentos modernos, acompanhamento nutricional básico e treinos "
                "personalizados de acordo com o seu perfil físico."
            )
            tk.Label(
                frame,
                text=sobre,
                font=("Arial", 11),
                bg="#ffffff",
                fg="#485460",
                wraplength=550,
                justify="left",
            ).pack(anchor="w", pady=(0, 20))

            # Informações práticas
            info_frame = tk.Frame(frame, bg="#f1f2f6", padx=15, pady=15)
            info_frame.pack(fill="x", pady=10)

            detalhes = [
                "📍 Endereço: Av. João Paulo II & Tv.Estrela, 982 - Marco",
                "⏰ Horário: Segunda a Sexta (06h às 23h) | Sábados (08h às 14h)",
                "💪 Modalidades: Musculação, Funcional, Spinning e FitDance",
                "💳 Planos: Mensal (R$ 69,90) | Anual (R$ 80,00/mês)",
            ]

            for item in detalhes:
                tk.Label(
                    info_frame,
                    text=item,
                    font=("Arial", 10, "bold"),
                    bg="#f1f2f6",
                    fg="#2f3542",
                ).pack(anchor="w", pady=4)

            # Botão de chamada para ação
            btn_comecar = tk.Button(
                frame,
                text="Fazer Minha Inscrição Agora",
                font=("Arial", 11, "bold"),
                bg="#a0629b",
                fg="#1e272e",
                bd=0,
                padx=20,
                pady=10,
                cursor="hand2",
                command=lambda: self.notebook.select(self.tab_inscricao),
            )
            btn_comecar.pack(pady=25)

        # ABA 2: INSCRIÇÃO, IMC, DIETA E EXERCÍCIOS
        def construir_aba_inscricao(self):
            frame = tk.Frame(self.tab_inscricao, bg="#ffffff", padx=25, pady=20)
            frame.pack(expand=True, fill="both")

            tk.Label(
                frame,
                text="Cadastro do Aluno",
                font=("Arial", 15, "bold"),
                bg="#ffffff",
                fg="#1e272e",
            ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 15))

            # Campos do formulário
            campos = [
                ("Nome Completo:", "entry_nome"),
                ("Idade (anos):", "entry_idade"),
                ("Altura (ex: 1.75):", "entry_altura"),
                ("Peso (kg):", "entry_peso"),
            ]

            for idx, (texto, attr) in enumerate(campos, start=1):
                tk.Label(
                    frame, text=texto, font=("Arial", 10, "bold"), bg="#ffffff"
                ).grid(row=idx, column=0, sticky="w", pady=5)
                entry = tk.Entry(frame, font=("Arial", 11), width=30, bg="#f1f2f6")
                entry.grid(row=idx, column=1, sticky="w", padx=10, pady=5)
                setattr(self, attr, entry)

            # Botão Calcular e Matricular
            btn_salvar = tk.Button(
                frame,
                text="Finalizar Matrícula e Gerar Plano",
                font=("Arial", 10, "bold"),
                bg="#a0629b",
                fg="white",
                bd=0,
                padx=15,
                pady=8,
                cursor="hand2",
                command=self.processar_inscricao,
            )
            btn_salvar.grid(row=5, column=0, columnspan=2, pady=15, sticky="w")

            # Área de resultado (IMC + Dieta + Treino)
            self.texto_resultado = tk.Text(
                frame,
                height=11,
                width=68,
                font=("Arial", 10),
                bg="#f8f9fa",
                fg="#2f3542",
                padx=10,
                pady=10,
                state="disabled",
                wrap="word",
            )
            self.texto_resultado.grid(row=6, column=0, columnspan=2, pady=5)

        def processar_inscricao(self):
            nome = self.entry_nome.get().strip()
            idade_str = self.entry_idade.get().strip()
            altura_str = self.entry_altura.get().strip().replace(",", ".")
            peso_str = self.entry_peso.get().strip().replace(",", ".")

                # Validação simples
            if not nome or not idade_str or not altura_str or not peso_str:
                    messagebox.showwarning("Aviso", "Preencha todos os campos!")
                    return

            try:
                    idade = int(idade_str)
                    altura = float(altura_str)
                    peso = float(peso_str)
                    if altura <= 0 or peso <= 0 or idade <= 0:
                        raise ValueError
            except ValueError:
                    messagebox.showerror(
                        "Erro", "Insira valores numéricos válidos para idade, altura e peso."
                    )
                    return

                # Cálculo do IMC
            imc = peso / (altura**2)

                # Classificação, Dieta e Exercícios
            if imc < 18.5:
                    status = "Abaixo do peso"
                    dieta = (
                        "• Foco em superávit calórico saudável.\n"
                        "• Aumente o consumo de proteínas (ovos, frango, peixes) e carboidratos complexos (batata-doce, aveia, arroz integral).\n"
                        "• Faça de 5 a 6 refeições ao dia."
                    )
                    exercicios = (
                        "• Priorize musculação com cargas progressivas para hipertrofia.\n"
                        "• Reduza exercícios aeróbicos (cardio leve apenas 2x na semana por 15 min).\n"
                        "• Foco em exercícios compostos: agachamento, supino e remada."
                    )
            elif 18.5 <= imc < 25.0:
                    status = "Peso normal"
                    dieta = (
                        "• Dieta balanceada para manutenção e definição.\n"
                        "• Equilíbrio entre proteínas magras, gorduras boas (azeite, castanhas) e vegetais.\n"
                        "• Mantenha boa hidratação (mínimo 2L de água/dia)."
                    )
                    exercicios = (
                        "• Treino híbrido: Musculação (4x na semana) + Cardio moderado (3x na semana).\n"
                        "• Varie entre treinos de força e resistência muscular.\n"
                        "• Experimente aulas coletivas como Spinning ou Funcional."
                    )
            else:
                    status = "Acima do peso"
                    dieta = (
                        "• Foco em déficit calórico controlado.\n"
                        "• Priorize alimentos ricos em fibras (saladas, legumes) para maior saciedade.\n"
                        "• Evite açúcares refinados, frituras e bebidas alcoólicas."
                    )
                    exercicios = (
                        "• Combine exercícios aeróbicos (esteira, bicicleta ou elíptico 30-40 min) com musculação.\n"
                        "• Treinos em circuito para manter a frequência cardíaca elevada.\n"
                        "• Dê preferência a atividades de baixo impacto nas articulações no início."
                    )

                # Armazenando no dicionário
            self.alunos[nome.lower()] = {
                    "nome": nome,
                    "idade": idade,
                    "altura": altura,
                    "peso": peso,
                    "imc": imc,
                    "status": status,
                }

                # Exibindo o resultado na caixa de texto
            relatorio = (
                    f"MATRÍCULA CONFIRMADA PARA: {nome.upper()} ({idade} anos)\n"
                    f"SEU IMC: {imc:.2f} — Classificação: {status.upper()}\n"
                    f"{'-'*65}\n"
                    f"SUGESTÃO DE DIETA:\n{dieta}\n\n"
                    f"PLANO DE EXERCÍCIOS:\n{exercicios}"
                )

            self.texto_resultado.config(state="normal")
            self.texto_resultado.delete(1.0, tk.END)
            self.texto_resultado.insert(tk.END, relatorio)
            self.texto_resultado.config(state="disabled")

            messagebox.showinfo(
                    "Sucesso", f"Bem-vindo(a), {nome}! Sua matrícula foi realizada."
                )

    # ABA 3: DESMATRÍCULA
        def construir_aba_desmatricula(self):
            frame = tk.Frame(self.tab_desmatricula, bg="#ffffff", padx=30, pady=30)
            frame.pack(expand=True, fill="both")

            tk.Label(
                frame,
                text="Cancelar matricula",
                font=("Arial", 15, "bold"),
                bg="#ffffff",
                fg="#1e272e",
            ).pack(anchor="w", pady=(0, 15))

            tk.Label(
                frame,
                text="Nome completo do aluno:",
                font=("Arial", 10, "bold"),
                bg="#ffffff",
            ).pack(anchor="w", pady=5)

            self.entry_desmatricular = tk.Entry(
                frame, font=("Arial", 11), width=35, bg="#f1f2f6"
            )
            self.entry_desmatricular.pack(anchor="w", pady=5)

            tk.Button(
                frame,
                text="Cancelar matricula",
                font=("Arial", 10, "bold"),
                bg="#a0629b",
                fg="white",
                bd=0,
                padx=15,
                pady=8,
                cursor="hand2",
                command=self.processar_desmatricula,
            ).pack(anchor="w", pady=15)
        def processar_desmatricula(self):
            nome = self.entry_desmatricular.get().strip().lower()

            if not nome:
                    messagebox.showwarning(
                        "Aviso", "Digite o nome do aluno para cancelar."
                    )
                    return

            if nome not in self.alunos:
                messagebox.showerror(
                    "Não encontrado",
                    "Nenhum aluno matriculado com esse nome."
                )
                return

            nome_real = self.alunos[nome]["nome"]

            confirmar = messagebox.askyesno(
                "Confirmação",
                f"Tem certeza que deseja cancelar a matrícula de {nome_real}?"
            )

            if confirmar:
                del self.alunos[nome]
                self.entry_desmatricular.delete(0, tk.END)

                messagebox.showinfo(
                    "Desmatrícula Concluída",
                    f"A matrícula de {nome_real} foi removida do sistema."
                )

if __name__ == "__main__":
   root = tk.Tk()
   app = AcademiaApp(root)
   root.mainloop()