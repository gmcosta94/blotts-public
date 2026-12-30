#!/usr/bin/env python3
"""Sorteia a estante de demonstração e grava app/livros.js.

Os livros existem, mas a escolha, a ordem, o ano e o formato são aleatórios:
não descrevem as leituras de ninguém. A semente é fixa, então rodar de novo
dá o mesmo resultado.

Uso: python3 scripts/sortear_livros.py
"""
import json
import pathlib
import random

CATALOGO = {
    "Clássico": """Dom Casmurro|Machado de Assis
Memórias Póstumas de Brás Cubas|Machado de Assis
Quincas Borba|Machado de Assis
Vidas Secas|Graciliano Ramos
Orgulho e Preconceito|Jane Austen
Persuasão|Jane Austen
Crime e Castigo|Fiódor Dostoiévski
Noites Brancas|Fiódor Dostoiévski
Anna Kariênina|Liev Tolstói
Madame Bovary|Gustave Flaubert
Moby Dick|Herman Melville
Frankenstein|Mary Shelley
Drácula|Bram Stoker
O Cortiço|Aluísio Azevedo
A Metamorfose|Franz Kafka""",
    "Ficção": """Cem Anos de Solidão|Gabriel García Márquez
Capitães da Areia|Jorge Amado
A Hora da Estrela|Clarice Lispector
Torto Arado|Itamar Vieira Junior
Ensaio sobre a Cegueira|José Saramago
As Intermitências da Morte|José Saramago
Kindred|Octavia E. Butler
A Mão Esquerda da Escuridão|Ursula K. Le Guin
Duna|Frank Herbert
Fundação|Isaac Asimov
Eu, Robô|Isaac Asimov
Fahrenheit 451|Ray Bradbury
O Hobbit|J.R.R. Tolkien
Coraline|Neil Gaiman
Deuses Americanos|Neil Gaiman
Hibisco Roxo|Chimamanda Ngozi Adichie
Americanah|Chimamanda Ngozi Adichie
Kafka à Beira-Mar|Haruki Murakami
O Conto da Aia|Margaret Atwood
Project Hail Mary|Andy Weir|en
Klara and the Sun|Kazuo Ishiguro|en""",
    "Suspense": """Garota Exemplar|Gillian Flynn
Objetos Cortantes|Gillian Flynn
O Silêncio dos Inocentes|Thomas Harris
O Cão dos Baskerville|Arthur Conan Doyle
O Signo dos Quatro|Arthur Conan Doyle
O Nome da Rosa|Umberto Eco
A Sombra do Vento|Carlos Ruiz Zafón
O Iluminado|Stephen King
Misery|Stephen King
A Garota no Trem|Paula Hawkins
Rebecca|Daphne du Maurier
O Falcão Maltês|Dashiell Hammett
The Silent Patient|Alex Michaelides|en
In the Woods|Tana French|en""",
    "Romance": """O Amor nos Tempos do Cólera|Gabriel García Márquez
Um Dia|David Nicholls
Como Eu Era Antes de Você|Jojo Moyes
Os Sete Maridos de Evelyn Hugo|Taylor Jenkins Reid
Daisy Jones & The Six|Taylor Jenkins Reid
Pessoas Normais|Sally Rooney
Olhai os Lírios do Campo|Erico Verissimo
O Morro dos Ventos Uivantes|Emily Brontë""",
    "História": """SPQR|Mary Beard
Brasil: Uma Biografia|Lilia Schwarcz e Heloisa Starling
As Veias Abertas da América Latina|Eduardo Galeano
1808|Laurentino Gomes
Escravidão, volume 1|Laurentino Gomes
Armas, Germes e Aço|Jared Diamond
Colapso|Jared Diamond
O Diário de Anne Frank|Anne Frank
A Guerra Não Tem Rosto de Mulher|Svetlana Aleksiévitch""",
    "Não-Ficção": """Sapiens|Yuval Noah Harari
Uma Breve História do Tempo|Stephen Hawking
Cosmos|Carl Sagan
O Mundo Assombrado pelos Demônios|Carl Sagan
A Vida Imortal de Henrietta Lacks|Rebecca Skloot
O Gene Egoísta|Richard Dawkins
Breve História de Quase Tudo|Bill Bryson
Corpo: Um Guia para Usuários|Bill Bryson
O Imperador de Todos os Males|Siddhartha Mukherjee
Por que Nós Dormimos|Matthew Walker
A Sangue Frio|Truman Capote
Quarto de Despejo|Carolina Maria de Jesus
Entangled Life|Merlin Sheldrake|en
Invisible Women|Caroline Criado Perez|en""",
    "Filosofia": """O Mundo de Sofia|Jostein Gaarder
Meditações|Marco Aurélio
Assim Falou Zaratustra|Friedrich Nietzsche
O Mito de Sísifo|Albert Camus
Sociedade do Cansaço|Byung-Chul Han
A República|Platão""",
    "Carreira": """Faça Acontecer|Sheryl Sandberg
Empresas Feitas para Vencer|Jim Collins
A Marca da Vitória|Phil Knight
Comece pelo Porquê|Simon Sinek
Radical Candor|Kim Scott|en
O Lado Difícil das Situações Difíceis|Ben Horowitz""",
    "Produtividade": """The Checklist Manifesto|Atul Gawande|en
Make Time|Jake Knapp e John Zeratsky|en
Hiperfoco|Chris Bailey
Indistraível|Nir Eyal""",
    "Desenv. Pessoal": """Mindset|Carol S. Dweck
Rápido e Devagar|Daniel Kahneman
A Coragem de Ser Imperfeito|Brené Brown
O Cérebro que se Transforma|Norman Doidge
O Poder do Agora|Eckhart Tolle
O Poder dos Quietos|Susan Cain
Garra|Angela Duckworth
Talvez Você Deva Conversar com Alguém|Lori Gottlieb""",
    "Finanças": """O Investidor Inteligente|Benjamin Graham
Me Poupe!|Nathalia Arcuri
Misbehaving|Richard Thaler
A Bola de Neve|Alice Schroeder""",
    "Esportes": """Correr|Drauzio Varella
Do que Eu Falo Quando Eu Falo de Corrida|Haruki Murakami
Moneyball|Michael Lewis
Febre de Bola|Nick Hornby
Agassi: Autobiografia|Andre Agassi""",
}
# quantos livros em cada ano, contando de trás para a frente (0 = ano atual)
POR_ANO = {0: 19, 1: 21, 2: 14, 3: 17, 4: 11, 5: 16, 6: 9}

rnd = random.Random(20261230)
livros = []
for genero, linhas in CATALOGO.items():
    for linha in linhas.splitlines():
        titulo, autor, *resto = linha.split("|")
        livros.append(
            {
                "titulo": titulo,
                "autor": autor,
                "genero": genero,
                "tipo": rnd.choice(["Livro Físico", "Livro Físico", "Ebook"]),
                "idioma": "Inglês" if resto else "Português",
                "leitura": 1,
            }
        )
rnd.shuffle(livros)

estante = []
for ha in sorted(POR_ANO, reverse=True):
    for ordem in range(1, POR_ANO[ha] + 1):
        # de vez em quando, uma releitura de um livro de outro ano
        antigos = [b for b in estante if b["ha"] > ha + 1 and b["leitura"] == 1]
        relidos = {b["titulo"] for b in estante if b["leitura"] > 1}
        antigos = [b for b in antigos if b["titulo"] not in relidos]
        if antigos and rnd.random() < 0.06:
            b = {**rnd.choice(antigos), "leitura": 2}
        else:
            b = livros.pop()
        estante.append({**b, "ha": ha, "ordem": ordem, "status": "lido"})

estante.append({**livros.pop(), "status": "lendo"})
estante += [{**livros.pop(), "status": "fila"} for _ in range(3)]

saida = pathlib.Path(__file__).resolve().parent.parent / "app" / "livros.js"
corpo = ",\n".join("  " + json.dumps(b, ensure_ascii=False) for b in estante)
saida.write_text(
    "// Gerado por scripts/sortear_livros.py: escolha, ordem, ano e formato aleatórios.\n"
    "// `ha` = há quantos anos foi lido, para a estante estar sempre em dia.\n"
    f"window.LIVROS = [\n{corpo}\n];\n",
    encoding="utf-8",
)
print(f"{len(estante)} livros em {saida}; sobraram {len(livros)} no catálogo")
