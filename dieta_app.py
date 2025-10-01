import customtkinter as ctk
import google.generativeai as genai
import threading
from tkinter import messagebox
import datetime

# Configurar o tema
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class DietAppGemini(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("🍏 Gerador de Plano Dietético - Gemini AI")
        self.geometry("750x850")
        
        # Configuração da API Gemini
        self.api_key = "SUA_CHAVE_API_GEMINI_AQUI"  # Obtenha em: https://aistudio.google.com/
        self.configure_gemini()
        
        self.criar_interface()
        
    def configure_gemini(self):
        """Configura a API do Gemini"""
        try:
            if self.api_key != "SUA_CHAVE_API_GEMINI_AQUI":
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
            else:
                self.model = None
        except Exception as e:
            messagebox.showerror("Erro", f"Erro na configuração do Gemini: {str(e)}")
        
    def criar_interface(self):
        # Frame principal com scroll
        self.main_frame = ctk.CTkScrollableFrame(self, width=700, height=800)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Título
        title = ctk.CTkLabel(
            self.main_frame,
            text="🤖 Gerador de Plano Dietético - Gemini AI",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="#4285F4"
        )
        title.pack(pady=20)
        
        # Frame de informações pessoais
        self.criar_secao_informacoes_pessoais()  # NOME CORRIGIDO
        
        # Frame de objetivos
        self.criar_secao_objetivos()
        
        # Frame de preferências
        self.criar_secao_preferencias()
        
        # Botão gerar dieta
        self.criar_botoes()
        
        # Frame de resultados
        self.criar_secao_resultados()
        
    def criar_secao_informacoes_pessoais(self):  # NOME CORRIGIDO
        """Cria a seção de informações pessoais"""
        info_frame = ctk.CTkFrame(self.main_frame)
        info_frame.pack(pady=10, padx=10, fill="x")
        
        ctk.CTkLabel(
            info_frame,
            text="📊 Informações Pessoais",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        # Grid para organizar os campos
        grid_frame = ctk.CTkFrame(info_frame)
        grid_frame.pack(pady=10, padx=20, fill="x")
        
        # Linha 1
        ctk.CTkLabel(grid_frame, text="Idade (anos):").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.idade = ctk.CTkEntry(grid_frame, placeholder_text="Ex: 30", width=150)
        self.idade.grid(row=0, column=1, padx=5, pady=5)
        
        ctk.CTkLabel(grid_frame, text="Peso (kg):").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        self.peso = ctk.CTkEntry(grid_frame, placeholder_text="Ex: 70", width=150)
        self.peso.grid(row=0, column=3, padx=5, pady=5)
        
        # Linha 2
        ctk.CTkLabel(grid_frame, text="Altura (cm):").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.altura = ctk.CTkEntry(grid_frame, placeholder_text="Ex: 175", width=150)
        self.altura.grid(row=1, column=1, padx=5, pady=5)
        
        ctk.CTkLabel(grid_frame, text="Sexo:").grid(row=1, column=2, padx=5, pady=5, sticky="w")
        self.sexo = ctk.CTkComboBox(grid_frame, values=["Masculino", "Feminino"], width=150)
        self.sexo.set("Selecione")
        self.sexo.grid(row=1, column=3, padx=5, pady=5)
        
    def criar_secao_objetivos(self):
        """Cria a seção de objetivos"""
        objetivo_frame = ctk.CTkFrame(self.main_frame)
        objetivo_frame.pack(pady=10, padx=10, fill="x")
        
        ctk.CTkLabel(
            objetivo_frame,
            text="🎯 Objetivos",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        grid_frame = ctk.CTkFrame(objetivo_frame)
        grid_frame.pack(pady=10, padx=20, fill="x")
        
        # Objetivo principal
        ctk.CTkLabel(grid_frame, text="Objetivo Principal:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.objetivo = ctk.CTkComboBox(
            grid_frame,
            values=[
                "Perda de peso",
                "Ganho de massa muscular", 
                "Manutenção do peso",
                "Melhora da saúde",
                "Aumento de energia",
                "Definição muscular",
                "Performance esportiva"
            ],
            width=200
        )
        self.objetivo.set("Selecione o objetivo")
        self.objetivo.grid(row=0, column=1, padx=5, pady=5, columnspan=3, sticky="ew")
        
        # Nível de atividade
        ctk.CTkLabel(grid_frame, text="Nível de Atividade:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.atividade = ctk.CTkComboBox(
            grid_frame,
            values=[
                "Sedentário (pouco ou nenhum exercício)",
                "Levemente ativo (1-3 dias/semana)",
                "Moderadamente ativo (3-5 dias/semana)",
                "Muito ativo (6-7 dias/semana)",
                "Extremamente ativo (atleta profissional)"
            ],
            width=200
        )
        self.atividade.set("Selecione o nível")
        self.atividade.grid(row=1, column=1, padx=5, pady=5, columnspan=3, sticky="ew")
        
    def criar_secao_preferencias(self):
        """Cria a seção de preferências alimentares"""
        pref_frame = ctk.CTkFrame(self.main_frame)
        pref_frame.pack(pady=10, padx=10, fill="x")
        
        ctk.CTkLabel(
            pref_frame,
            text="🍽️ Preferências e Restrições",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        # Restrições alimentares
        ctk.CTkLabel(pref_frame, text="Restrições Alimentares:").pack(anchor="w", padx=20, pady=(5,0))
        self.restricoes = ctk.CTkTextbox(pref_frame, width=650, height=60)
        self.restricoes.pack(pady=5, padx=20, fill="x")
        self.restricoes.insert("1.0", "Ex: lactose, glúten, diabetes, hipertensão...")
        
        # Preferências alimentares
        ctk.CTkLabel(pref_frame, text="Preferências Alimentares:").pack(anchor="w", padx=20, pady=(10,0))
        self.preferencias = ctk.CTkTextbox(pref_frame, width=650, height=60)
        self.preferencias.pack(pady=5, padx=20, fill="x")
        self.preferencias.insert("1.0", "Ex: comida japonesa, frango, vegetariano...")
        
        # Alimentos preferidos
        ctk.CTkLabel(pref_frame, text="Alimentos que gosta:").pack(anchor="w", padx=20, pady=(10,0))
        self.alimentos_gosta = ctk.CTkEntry(pref_frame, placeholder_text="Ex: frango, batata doce, abacate...", width=650)
        self.alimentos_gosta.pack(pady=5, padx=20, fill="x")
        
        # Alimentos que não gosta
        ctk.CTkLabel(pref_frame, text="Alimentos que não gosta:").pack(anchor="w", padx=20, pady=(10,0))
        self.alimentos_nao_gosta = ctk.CTkEntry(pref_frame, placeholder_text="Ex: peixe, brócolis, ovo...", width=650)
        self.alimentos_nao_gosta.pack(pady=5, padx=20, fill="x")
        
    def criar_botoes(self):
        """Cria os botões de ação"""
        btn_frame = ctk.CTkFrame(self.main_frame)
        btn_frame.pack(pady=20, padx=10, fill="x")
        
        # Botão principal
        self.gerar_btn = ctk.CTkButton(
            btn_frame,
            text="🤖 Gerar Plano Dietético com Gemini AI",
            command=self.gerar_dieta_thread,
            width=400,
            height=45,
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color="#4285F4",
            hover_color="#3367D6"
        )
        self.gerar_btn.pack(pady=10)
        
        # Botão para limpar
        self.limpar_btn = ctk.CTkButton(
            btn_frame,
            text="🔄 Limpar Campos",
            command=self.limpar_campos,
            width=200,
            height=35,
            fg_color="#FF6D00",
            hover_color="#E65100"
        )
        self.limpar_btn.pack(pady=5)
        
        # Progress bar
        self.progress = ctk.CTkProgressBar(btn_frame)
        self.progress.pack(pady=10, padx=20, fill="x")
        self.progress.set(0)
        
        # Status
        self.status_label = ctk.CTkLabel(btn_frame, text="Preparado para gerar plano dietético")
        self.status_label.pack(pady=5)
        
    def criar_secao_resultados(self):
        """Cria a seção de resultados"""
        resultado_frame = ctk.CTkFrame(self.main_frame)
        resultado_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        ctk.CTkLabel(
            resultado_frame,
            text="📋 Plano Dietético Gerado",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(pady=10)
        
        # Área de texto para resultados
        self.resultado_texto = ctk.CTkTextbox(
            resultado_frame,
            width=700,
            height=400,
            font=ctk.CTkFont(family="Arial", size=12),
            wrap="word"
        )
        self.resultado_texto.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Botão para salvar
        self.salvar_btn = ctk.CTkButton(
            resultado_frame,
            text="💾 Salvar Plano",
            command=self.salvar_plano,
            width=150,
            state="disabled"
        )
        self.salvar_btn.pack(pady=10)
    
    def validar_campos(self):
        """Valida se todos os campos obrigatórios foram preenchidos"""
        campos_obrigatorios = [
            (self.idade, "idade"),
            (self.peso, "peso"),
            (self.altura, "altura")
        ]
        
        for campo, nome in campos_obrigatorios:
            valor = campo.get().strip()
            if not valor:
                messagebox.showerror("Erro", f"Por favor, preencha o campo {nome}!")
                campo.focus()
                return False
            # Validar se é número
            try:
                float(valor)
            except ValueError:
                messagebox.showerror("Erro", f"O campo {nome} deve conter apenas números!")
                campo.focus()
                return False
        
        if self.sexo.get() == "Selecione":
            messagebox.showerror("Erro", "Por favor, selecione o sexo!")
            self.sexo.focus()
            return False
            
        if self.objetivo.get() == "Selecione o objetivo":
            messagebox.showerror("Erro", "Por favor, selecione o objetivo!")
            self.objetivo.focus()
            return False
            
        return True
    
    def limpar_campos(self):
        """Limpa todos os campos do formulário"""
        self.idade.delete(0, 'end')
        self.peso.delete(0, 'end')
        self.altura.delete(0, 'end')
        self.sexo.set("Selecione")
        self.objetivo.set("Selecione o objetivo")
        self.atividade.set("Selecione o nível")
        self.restricoes.delete("1.0", "end")
        self.preferencias.delete("1.0", "end")
        self.alimentos_gosta.delete(0, 'end')
        self.alimentos_nao_gosta.delete(0, 'end')
        self.resultado_texto.delete("1.0", "end")
        self.salvar_btn.configure(state="disabled")
        self.status_label.configure(text="Campos limpos - Pronto para novo plano")
    
    def gerar_dieta_thread(self):
        """Executa a geração da dieta em uma thread separada"""
        if not self.validar_campos():
            return
            
        if not self.model:
            messagebox.showerror(
                "Erro de Configuração", 
                "Por favor, configure sua chave da Google Gemini API!\n\n"
                "1. Acesse: https://aistudio.google.com/\n"
                "2. Faça login com sua conta Google\n"
                "3. Clique em 'Get API Key' e crie uma nova chave\n"
                "4. Substitua 'SUA_CHAVE_API_GEMINI_AQUI' pela sua chave real"
            )
            return
        
        # Desabilitar botão durante o processamento
        self.gerar_btn.configure(state="disabled")
        self.salvar_btn.configure(state="disabled")
        self.progress.set(0.2)
        self.status_label.configure(text="Conectando com Gemini AI...")
        
        # Executar em thread separada
        thread = threading.Thread(target=self.gerar_dieta_gemini)
        thread.daemon = True
        thread.start()
    
    def gerar_dieta_gemini(self):
        """Gera o plano dietético usando a API do Gemini"""
        try:
            # Coletar dados
            dados = self.coletar_dados_usuario()
            
            # Atualizar progresso
            self.after(0, lambda: self.progress.set(0.4))
            self.after(0, lambda: self.status_label.configure(text="Criando prompt personalizado..."))
            
            # Criar prompt para o Gemini
            prompt = self.criar_prompt_dieta(dados)
            
            # Atualizar progresso
            self.after(0, lambda: self.progress.set(0.6))
            self.after(0, lambda: self.status_label.configure(text="Gerando plano com IA..."))
            
            # Fazer requisição para o Gemini
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2000,
                )
            )
            
            # Atualizar progresso
            self.after(0, lambda: self.progress.set(0.9))
            self.after(0, lambda: self.status_label.configure(text="Processando resposta..."))
            
            # Mostrar resultado
            plano_dieta = response.text
            
            self.after(0, self.mostrar_resultado, plano_dieta)
                
        except Exception as e:
            self.after(0, self.mostrar_erro, f"Erro ao gerar plano: {str(e)}")
    
    def coletar_dados_usuario(self):
        """Coleta e organiza os dados do usuário"""
        return {
            "idade": self.idade.get().strip(),
            "peso": self.peso.get().strip(),
            "altura": self.altura.get().strip(),
            "sexo": self.sexo.get(),
            "objetivo": self.objetivo.get(),
            "atividade": self.atividade.get(),
            "restricoes": self.restricoes.get("1.0", "end-1c").strip(),
            "preferencias": self.preferencias.get("1.0", "end-1c").strip(),
            "alimentos_gosta": self.alimentos_gosta.get().strip(),
            "alimentos_nao_gosta": self.alimentos_nao_gosta.get().strip()
        }
    
    def criar_prompt_dieta(self, dados):
        """Cria um prompt detalhado para o Gemini"""
        return f"""
        Atue como um nutricionista especializado e crie um plano dietético COMPLETO e PERSONALIZADO baseado nas seguintes informações:

        INFORMAÇÕES DO PACIENTE:
        - Idade: {dados['idade']} anos
        - Peso: {dados['peso']} kg
        - Altura: {dados['altura']} cm
        - Sexo: {dados['sexo']}
        - Objetivo: {dados['objetivo']}
        - Nível de atividade: {dados['atividade']}
        - Restrições alimentares: {dados['restricoes']}
        - Preferências alimentares: {dados['preferencias']}
        - Alimentos preferidos: {dados['alimentos_gosta']}
        - Alimentos a evitar: {dados['alimentos_nao_gosta']}

        FORMATO SOLICITADO (use emojis e seja motivador):

        🎯 PLANO DIETÉTICO PERSONALIZADO

        📊 DADOS CALÓRICOS E NUTRICIONAIS
        • Calorias diárias recomendadas: [valor] kcal
        • Distribuição de macronutrientes:
          - Proteínas: [%] ([valor]g)
          - Carboidratos: [%] ([valor]g)
          - Gorduras: [%] ([valor]g)

        🍽️ CARDÁPIO SEMANAL DETALHADO
        [Forneça um cardápio completo para 7 dias, incluindo:]
        • Café da manhã
        • Lanche da manhã
        • Almoço
        • Lanche da tarde
        • Jantar
        • Ceia (se necessário)

        🛒 LISTA DE COMPRAS ORGANIZADA
        [Agrupe por categorias: frutas, vegetais, proteínas, etc.]

        💡 RECOMENDAÇÕES ESPECÍFICAS
        • Dicas para atingir o objetivo
        • Horários das refeições
        • Combinações alimentares
        • Alimentos a priorizar e evitar

        💧 HIDRATAÇÃO
        • Recomendações de água
        • Bebidas permitidas

        ⚠️ OBSERVAÇÕES IMPORTANTES
        [Considerações sobre restrições e preferências]

        Seja detalhado, prático e encorajador. Use uma linguagem clara e acessível.
        """
    
    def mostrar_resultado(self, plano_dieta):
        """Mostra o resultado na interface"""
        self.progress.set(1.0)
        self.resultado_texto.delete("1.0", "end")
        self.resultado_texto.insert("1.0", plano_dieta)
        self.status_label.configure(text="Plano gerado com sucesso! ✅")
        self.gerar_btn.configure(state="normal")
        self.salvar_btn.configure(state="normal")
        
        # Reset progress bar após 2 segundos
        self.after(2000, lambda: self.progress.set(0))
        self.after(2000, lambda: self.status_label.configure(text="Pronto para gerar novo plano"))
    
    def mostrar_erro(self, mensagem_erro):
        """Mostra mensagem de erro"""
        self.progress.set(0)
        self.status_label.configure(text="Erro ao gerar plano! ❌")
        messagebox.showerror("Erro do Gemini", mensagem_erro)
        self.gerar_btn.configure(state="normal")
    
    def salvar_plano(self):
        """Salva o plano em um arquivo de texto"""
        try:
            plano = self.resultado_texto.get("1.0", "end-1c")
            if not plano.strip():
                messagebox.showwarning("Aviso", "Nenhum plano para salvar!")
                return
            
            # Criar nome do arquivo com dados do usuário
            nome_arquivo = f"plano_dietetico_{self.objetivo.get().replace(' ', '_')}_{self.peso.get()}kg.txt"
            
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                f.write("PLANO DIETÉTICO PERSONALIZADO\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Paciente: {self.idade.get()} anos, {self.peso.get()}kg, {self.altura.get()}cm\n")
                f.write(f"Objetivo: {self.objetivo.get()}\n")
                f.write(f"Data: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n")
                f.write("=" * 50 + "\n\n")
                f.write(plano)
            
            messagebox.showinfo("Sucesso", f"Plano salvo como: {nome_arquivo}")
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar arquivo: {str(e)}")

# Versão alternativa sem API (para teste)
class DietAppGeminiLocal(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🍏 Gerador de Plano Dietético - Versão Local")
        self.geometry("600x700")
        self.criar_interface_local()
    
    def criar_interface_local(self):
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        title = ctk.CTkLabel(
            main_frame,
            text="🥗 Gerador de Plano Dietético (Local)",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title.pack(pady=20)
        
        # Campos simples
        self.entry_objetivo = ctk.CTkEntry(
            main_frame,
            placeholder_text="Seu objetivo principal",
            width=400
        )
        self.entry_objetivo.pack(pady=10)
        
        btn_gerar = ctk.CTkButton(
            main_frame,
            text="Gerar Plano Básico",
            command=self.gerar_plano_local,
            width=200
        )
        btn_gerar.pack(pady=20)
        
        self.texto_resultado = ctk.CTkTextbox(main_frame, width=550, height=400)
        self.texto_resultado.pack(pady=10)
    
    def gerar_plano_local(self):
        objetivo = self.entry_objetivo.get().lower()
        
        planos_base = {
            "perder": """
            🥗 PLANO PARA PERDA DE PESO - GEMINI
            
            📊 METAS DIÁRIAS:
            • Calorias: 1500-1800 kcal
            • Proteínas: 120-150g
            • Carboidratos: 150-200g
            • Gorduras: 40-60g
            
            💡 DICAS GEMINI:
            • Foque em alimentos integrais
            • Mantenha-se hidratado
            • Combine dieta com exercícios
            • Durma 7-8 horas por noite
            
            Este é um plano básico. Use a versão completa com Gemini AI para um plano personalizado!
            """,
            
            "ganhar": """
            💪 PLANO PARA GANHO MUSCULAR - GEMINI
            
            📊 METAS DIÁRIAS:
            • Calorias: 2500-3000 kcal
            • Proteínas: 150-180g
            • Carboidratos: 300-350g
            • Gorduras: 60-80g
            
            💡 DICAS GEMINI:
            • Proteínas em todas as refeições
            • Carboidratos complexos pré-treino
            • Sono adequado para recuperação
            • Treino consistente
            
            Este é um plano básico. Use a versão completa com Gemini AI para um plano personalizado!
            """
        }
        
        plano = "💡 Digite 'perder' para emagrecimento ou 'ganhar' para massa muscular. Use a versão completa com Gemini AI para planos personalizados!"
        
        for palavra_chave, texto_plano in planos_base.items():
            if palavra_chave in objetivo:
                plano = texto_plano
                break
        
        self.texto_resultado.delete("1.0", "end")
        self.texto_resultado.insert("1.0", plano)

if __name__ == "__main__":
    # Para usar com API do Gemini (necessário ter chave):
    app = DietAppGemini()
    
    # Para versão local sem API (use esta para teste):
    # app = DietAppGeminiLocal()
    
    app.mainloop()
