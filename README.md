# Semáforo Inteligente com Python

Projeto simples desenvolvido em Python para simular uma inteligência artificial que reconhece a cor principal de uma imagem e toma uma decisão baseada nas cores de um semáforo.

A aplicação analisa uma imagem escolhida pelo usuário, identifica se ela se parece mais com **vermelho**, **amarelo** ou **verde**, e exibe a ação correspondente:

- **Vermelho:** PARE
- **Amarelo:** ATENÇÃO
- **Verde:** SIGA

## Objetivo

O objetivo do projeto é demonstrar, de forma simples e visual, como um programa pode tomar decisões a partir da análise de dados.

Neste caso, a imagem é transformada em informações numéricas usando os valores de cor RGB. Depois, o programa compara esses valores com as cores de referência do semáforo.

## Tecnologias usadas

O projeto foi feito usando apenas bibliotecas que já vêm com o Python, sem necessidade de instalação externa:

- `tkinter`: criação da interface gráfica
- `math`: cálculos matemáticos

## Como funciona

1. O usuário executa o programa.
2. Uma janela é aberta.
3. O usuário escolhe uma imagem no computador.
4. O programa calcula a cor média da imagem.
5. A cor média é comparada com as cores vermelho, amarelo e verde.
6. A cor mais parecida é escolhida.
7. O semáforo é exibido com a luz correspondente acesa.

## Como a decisão é feita

Cada cor da imagem é representada pelo padrão RGB:

- `R`: quantidade de vermelho
- `G`: quantidade de verde
- `B`: quantidade de azul

O programa calcula a média desses valores na imagem e depois mede a distância entre essa média e as cores de referência do semáforo.

Quanto menor a distância, mais parecida a imagem é com aquela cor.

## Como executar

Clone o repositório ou baixe os arquivos e execute o arquivo principal:

```bash
python app.py
```

Depois disso, clique em **Escolher imagem** e selecione uma imagem no formato `.png`.

## Observação

Para manter o projeto simples e sem bibliotecas externas, o programa utiliza o `tkinter.PhotoImage`, que funciona melhor com imagens `.png` ou `.gif`.

Por isso, é recomendado usar imagens no formato `.png`.

## Exemplo de uso

- Escolha uma imagem com bastante vermelho para o sistema indicar **PARE**.
- Escolha uma imagem com bastante amarelo para o sistema indicar **ATENÇÃO**.
- Escolha uma imagem com bastante verde para o sistema indicar **SIGA**.

## Conclusão

Mesmo sendo um projeto simples, ele mostra uma ideia importante da inteligência artificial: transformar dados em números, comparar padrões e tomar uma decisão com base no resultado.

---

Desenvolvido por **Marlon Reis** e **Victor Manoel**.
