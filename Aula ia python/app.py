"""
Projeto: Semaforo Inteligente

Bibliotecas usadas:
- tkinter: cria a janela, botoes, textos e desenhos.
- math: ajuda nos calculos.

Como usar:
1. Execute este arquivo no VSCode.
2. Clique em "Escolher imagem".
3. Selecione uma imagem com bastante vermelho, amarelo ou verde.
4. O programa analisa a cor dominante e acende o semaforo.
"""

import math
import tkinter as tk
from tkinter import filedialog, messagebox


# ============================================================
# BLOCO 1 - CONFIGURACOES DO PROJETO
# ============================================================
# Aqui ficam as cores de referencia do semaforo.
# A "IA" vai comparar a imagem escolhida com essas cores.

CORES_REFERENCIA = {
    "VERMELHO": {
        "rgb": (255, 40, 40),
        "acao": "PARE"
    },
    "AMARELO": {
        "rgb": (255, 220, 40),
        "acao": "ATENCAO"
    },
    "VERDE": {
        "rgb": (40, 210, 80),
        "acao": "SIGA"
    }
}


# ============================================================
# BLOCO 2 - PEGAR A COR MEDIA DA IMAGEM
# ============================================================
# A imagem e formada por muitos pixels.
# Cada pixel tem uma cor no formato RGB:
# R = vermelho, G = verde, B = azul.
#
# Esta funcao pega varios pixels da imagem e calcula a media das cores.
# Em vez de olhar pixel por pixel, ela cria uma "assinatura" da imagem.

def calcular_cor_media(imagem):
    largura = imagem.width()
    altura = imagem.height()

    soma_r = 0
    soma_g = 0
    soma_b = 0
    quantidade = 0

    # O passo serve para nao precisar analisar todos os pixels.
    # Isso deixa o programa mais rapido em imagens grandes.
    passo_x = max(1, largura // 120)
    passo_y = max(1, altura // 120)

    for x in range(0, largura, passo_x):
        for y in range(0, altura, passo_y):
            cor = imagem.get(x, y)

            # Em algumas versoes, tkinter retorna a cor como string.
            # Exemplo: "#ff0000".
            if isinstance(cor, str):
                r = int(cor[1:3], 16)
                g = int(cor[3:5], 16)
                b = int(cor[5:7], 16)
            else:
                r, g, b = cor[:3]

            soma_r += r
            soma_g += g
            soma_b += b
            quantidade += 1

    media_r = soma_r / quantidade
    media_g = soma_g / quantidade
    media_b = soma_b / quantidade

    return media_r, media_g, media_b


# ============================================================
# BLOCO 3 - COMPARAR CORES
# ============================================================
# Aqui acontece a decisao.
# O programa calcula a distancia entre a cor media da imagem e cada cor
# do semaforo.
#
# Quanto menor a distancia, mais parecida a imagem e com aquela cor.

def calcular_distancia(cor_1, cor_2):
    r1, g1, b1 = cor_1
    r2, g2, b2 = cor_2

    distancia = math.sqrt(
        (r1 - r2) ** 2 +
        (g1 - g2) ** 2 +
        (b1 - b2) ** 2
    )

    return distancia


def classificar_cor(cor_media):
    resultados = {}

    for nome_cor, dados in CORES_REFERENCIA.items():
        distancia = calcular_distancia(cor_media, dados["rgb"])
        resultados[nome_cor] = distancia

    cor_detectada = min(resultados, key=resultados.get)
    menor_distancia = resultados[cor_detectada]

    # A maior distancia possivel entre duas cores RGB e aproximadamente 441.
    # Usamos isso para transformar o erro em uma confianca aproximada.
    confianca = 100 - (menor_distancia / 441) * 100
    confianca = max(0, min(100, confianca))

    return cor_detectada, confianca, resultados


# ============================================================
# BLOCO 4 - INTERFACE DO APLICATIVO
# ============================================================
# Esta classe cria a janela do programa.
# Ela tem:
# - botao para escolher imagem
# - area para mostrar a imagem
# - texto com resultado
# - semaforo desenhado no canvas

class SemaforoInteligente:
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Semaforo Inteligente")
        self.janela.geometry("900x560")
        self.janela.configure(bg="#f4f4f4")

        self.imagem_original = None
        self.imagem_exibida = None

        self.criar_tela()
        self.desenhar_semaforo()

    def criar_tela(self):
        titulo = tk.Label(
            self.janela,
            text="Semaforo Inteligente",
            font=("Arial", 24, "bold"),
            bg="#f4f4f4",
            fg="#202020"
        )
        titulo.pack(pady=15)

        area_principal = tk.Frame(self.janela, bg="#f4f4f4")
        area_principal.pack(fill="both", expand=True, padx=20, pady=10)

        area_esquerda = tk.Frame(area_principal, bg="#f4f4f4")
        area_esquerda.pack(side="left", fill="both", expand=True)

        area_direita = tk.Frame(area_principal, bg="#f4f4f4")
        area_direita.pack(side="right", fill="y", padx=20)

        self.botao = tk.Button(
            area_esquerda,
            text="Escolher imagem",
            font=("Arial", 14, "bold"),
            command=self.escolher_imagem,
            bg="#202020",
            fg="white",
            padx=18,
            pady=10
        )
        self.botao.pack(anchor="w", pady=10)

        self.texto_resultado = tk.Label(
            area_esquerda,
            text="Escolha uma imagem PNG com vermelho, amarelo ou verde.",
            font=("Arial", 13),
            bg="#f4f4f4",
            fg="#202020",
            justify="left"
        )
        self.texto_resultado.pack(anchor="w", pady=10)

        self.canvas_imagem = tk.Canvas(
            area_esquerda,
            width=430,
            height=300,
            bg="white",
            highlightthickness=1,
            highlightbackground="#cccccc"
        )
        self.canvas_imagem.pack(anchor="w", pady=10)

        self.canvas_semaforo = tk.Canvas(
            area_direita,
            width=220,
            height=420,
            bg="#f4f4f4",
            highlightthickness=0
        )
        self.canvas_semaforo.pack()

        self.texto_acao = tk.Label(
            area_direita,
            text="Aguardando imagem",
            font=("Arial", 20, "bold"),
            bg="#f4f4f4",
            fg="#202020"
        )
        self.texto_acao.pack(pady=10)

    def escolher_imagem(self):
        caminho = filedialog.askopenfilename(
            title="Escolha uma imagem",
            filetypes=[
                ("Imagens PNG", "*.png"),
                ("Imagens GIF", "*.gif"),
                ("Todos os arquivos", "*.*")
            ]
        )

        if not caminho:
            return

        try:
            self.imagem_original = tk.PhotoImage(file=caminho)
        except tk.TclError:
            messagebox.showerror(
                "Erro ao abrir imagem",
                "Nao consegui abrir essa imagem.\n\n"
                "Para esta versao sem bibliotecas externas, use PNG ou GIF."
            )
            return

        self.analisar_imagem()

    def analisar_imagem(self):
        cor_media = calcular_cor_media(self.imagem_original)
        cor_detectada, confianca, resultados = classificar_cor(cor_media)
        acao = CORES_REFERENCIA[cor_detectada]["acao"]

        self.mostrar_imagem()
        self.desenhar_semaforo(cor_detectada)

        r, g, b = cor_media

        texto = (
            f"Cor media encontrada: RGB({r:.0f}, {g:.0f}, {b:.0f})\n"
            f"Cor detectada pela IA: {cor_detectada}\n"
            f"Confianca aproximada: {confianca:.1f}%\n\n"
            "Diferenca para cada cor:\n"
            f"Vermelho: {resultados['VERMELHO']:.1f}\n"
            f"Amarelo: {resultados['AMARELO']:.1f}\n"
            f"Verde: {resultados['VERDE']:.1f}"
        )

        self.texto_resultado.config(text=texto)
        self.texto_acao.config(text=acao, fg=self.cor_visual(cor_detectada))

    def mostrar_imagem(self):
        largura = self.imagem_original.width()
        altura = self.imagem_original.height()

        escala_largura = max(1, math.ceil(largura / 430))
        escala_altura = max(1, math.ceil(altura / 300))
        escala = max(escala_largura, escala_altura)

        self.imagem_exibida = self.imagem_original.subsample(escala, escala)

        self.canvas_imagem.delete("all")
        self.canvas_imagem.create_image(
            215,
            150,
            image=self.imagem_exibida,
            anchor="center"
        )

    def desenhar_semaforo(self, cor_ativa=None):
        self.canvas_semaforo.delete("all")

        self.canvas_semaforo.create_rectangle(
            50,
            30,
            170,
            360,
            fill="#202020",
            outline="#000000",
            width=4
        )

        self.desenhar_luz("VERMELHO", 110, 90, cor_ativa)
        self.desenhar_luz("AMARELO", 110, 195, cor_ativa)
        self.desenhar_luz("VERDE", 110, 300, cor_ativa)

        self.canvas_semaforo.create_rectangle(
            95,
            360,
            125,
            410,
            fill="#202020",
            outline="#000000"
        )

    def desenhar_luz(self, nome_cor, x, y, cor_ativa):
        cor = self.cor_visual(nome_cor)

        if nome_cor == cor_ativa:
            preenchimento = cor
            contorno = "white"
            largura_contorno = 4
        else:
            preenchimento = "#3a3a3a"
            contorno = "#555555"
            largura_contorno = 2

        self.canvas_semaforo.create_oval(
            x - 38,
            y - 38,
            x + 38,
            y + 38,
            fill=preenchimento,
            outline=contorno,
            width=largura_contorno
        )

    def cor_visual(self, nome_cor):
        cores = {
            "VERMELHO": "#e53935",
            "AMARELO": "#fbc02d",
            "VERDE": "#43a047"
        }

        return cores[nome_cor]

    def executar(self):
        self.janela.mainloop()


# ============================================================
# BLOCO 5 - INICIAR O PROGRAMA
# ============================================================
# Esta parte so roda quando voce executa o arquivo app.py diretamente.

if __name__ == "__main__":
    app = SemaforoInteligente()
    app.executar()
