from tkinter import Tk, Label, Button
import random

# --- Variáveis Globais (Modelo de Dados) ---
OPCOES = ['🪨 Pedra', '✂️ Tesoura', '🧻 Papel']
PONTUACAO_USUARIO = 0
PONTUACAO_COMPUTADOR = 0

# --- Funções de Lógica do Jogo ---

def determinar_vencedor(escolha_usuario, escolha_computador):
    """Determina o resultado da rodada."""
    global PONTUACAO_USUARIO, PONTUACAO_COMPUTADOR
    
    # Extrai o nome da opção (ex: "Pedra")
    u = escolha_usuario.split()[1] 
    c = escolha_computador.split()[1]

    if u == c:
        resultado = "Foi EMPATE!"
    elif (u == "Pedra" and c == "Tesoura") or \
         (u == "Tesoura" and c == "Papel") or \
         (u == "Papel" and c == "Pedra"):
        resultado = "Você GANHOU!"
        PONTUACAO_USUARIO += 1
    else:
        resultado = "Você PERDEU!"
        PONTUACAO_COMPUTADOR += 1
        
    atualizar_interface(escolha_usuario, escolha_computador, resultado)

def jogar(escolha_usuario):
    """Função chamada ao clicar em um botão."""
    escolha_computador = random.choice(OPCOES)
    determinar_vencedor(escolha_usuario, escolha_computador)

def atualizar_interface(usuario, computador, resultado):
    """Atualiza os labels de pontuação e resultado."""
    label_escolha.config(text=f"Sua Escolha: {usuario}\nComputador Escolheu: {computador}")
    label_resultado.config(text=resultado)
    label_pontuacao.config(text=f"Placar: Você {PONTUACAO_USUARIO} x {PONTUACAO_COMPUTADOR} Comp.")

# --- Configuração da Interface (View/Tkinter) ---

# 1. Cria a janela principal
jogo_pool = Tk()
jogo_pool.title("Pedra, Papel e Tesoura")
jogo_pool.geometry("400x300")
jogo_pool.config(padx=10, pady=10)

# 2. Título do Jogo
Label(jogo_pool, text="Escolha seu Jogo!", font=("Arial", 16, "bold")).pack(pady=10)

# 3. Botões de Escolha
for opcao in OPCOES:
    # O comando lambda permite passar o argumento 'opcao' para a função 'jogar'
    Button(jogo_pool, 
           text=opcao, 
           width=10,
           command=lambda o=opcao: jogar(o)
          ).pack(side="left", padx=5)

# 4. Labels de Resultado e Pontuação
label_escolha = Label(jogo_pool, text="Faça sua escolha!", pady=10)
label_escolha.pack()

label_resultado = Label(jogo_pool, text="...", font=("Arial", 12, "italic"))
label_resultado.pack()

label_pontuacao = Label(jogo_pool, text="Placar: 0 x 0", font=("Arial", 12))
label_pontuacao.pack(pady=10)

# 5. Inicia o loop principal da interface
jogo_pool.mainloop()
