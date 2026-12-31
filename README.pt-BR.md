# Blotts

[English](README.md) | **Português**

**Um registro de leituras com cara de estante: cada livro terminado vira uma lombada na prateleira.**

JavaScript puro num único arquivo HTML · roda como artefato do Claude, com banco de documentos e chamadas ao Claude · sem etapa de build

<p align="center">
  <img src="docs/imagens/estante.png" alt="A estante: os livros do ano como lombadas, o livro em leitura e as vagas que faltam para a meta" width="860">
</p>

**[Experimente no navegador](https://gmcosta94.github.io/blotts-public/app/)**

> Vitrine pública de um repositório privado. **Os livros daqui são aleatórios**: os títulos existem, mas a escolha, a ordem, os anos e os formatos saem de [um script](scripts/sortear_livros.py) e não descrevem as leituras de ninguém.

## O problema

Planilha é ótima para registrar livros e sem graça para olhar. O Blotts mantém o registro simples (título, autor, gênero, formato, idioma) e faz dele algo que dá vontade de abrir: uma estante que enche ao longo do ano e responde perguntas que a planilha não respondia.

## Telas

| | |
|---|---|
| ![Insights no modo escuro](docs/imagens/insights-escuro.png) | ![Estante e insights no celular](docs/imagens/celular.png) |
| **Insights**: o que dizem os últimos 30 livros, os anos lado a lado, os gêneros sumidos, os autores para reencontrar e as releituras. | **Celular**: abas no rodapé e a mesma estante, rearrumada para caber. |

## Como uma lombada é desenhada

Nada é imagem. Cada lombada sai dos dados:

- a **cor** é o gênero (ou o formato, ou o idioma: você escolhe);
- a **forma** é o formato: Kindle é mais fino e tem canto redondo, livro físico varia em altura e espessura;
- a **letra** segue o autor, então livros do mesmo autor combinam na prateleira;
- uma **faixa clara no pé** marca o livro lido em inglês;
- a **largura cresce até o título caber**, então nenhum título é cortado.

Alguns livros ficam inclinados e outros deitados em pilha. A escolha sai de um hash do título, então o livro tem a mesma cara em toda visita. A pilha que não cabe no resto da prateleira volta a ficar em pé. Os livros que faltam para a meta do ano são vagas tracejadas, e o que está em leitura já guarda o seu lugar, em âmbar.

## Decisões de engenharia

- **Um arquivo, sem framework.** A página precisa abrir dentro de um artefato do Claude, então não há build nem dependência além das fontes.
- **Derivado, nunca guardado.** O banco tem só os livros e as metas de cada ano. Contagens, recordes, maratonas de autor e "faz tempo que não aparece" são calculados da lista a cada mudança.
- **IA onde digitar incomoda.** No claude.ai, o app pede ao Claude para identificar um título digitado pela metade (autor, gênero e idioma vêm preenchidos) e para sugerir a próxima leitura. O que já está na estante é filtrado no código, não só no prompt.
- **Uma emenda fina com a plataforma.** O app conversa com `window.claude`. Neste repositório, [`app/demo.js`](app/demo.js) cumpre o mesmo contrato com `localStorage`, então o código do app é o que está no ar, menos uma tabelinha que fixa a letra de alguns autores. As funções de IA ficam desligadas aqui, e o app esconde os botões delas.
- **Uma vitrine que se recusa a vazar.** O script que atualiza este repositório compara cada arquivo de texto com o registro real e para se achar um único título dele.

## Identidade

A linha visual se chama "Papel e tinta": papel quente, um só azul-tinta para toda ação, âmbar só para o livro em leitura. O nome vem de Flourish and Blotts, a livraria de Harry Potter (Floreios e Borrões), e a marca é um **b** feito de uma lombada e um borrão de tinta.

## Ter o seu

Para usar de verdade, com os seus dados guardados na sua conta do Claude, cole este pedido no [Claude Code](https://claude.com/claude-code). A sua conta precisa ter artefatos.

```text
Quero a minha própria cópia do app Blotts, vazia.

1. Baixe https://raw.githubusercontent.com/gmcosta94/blotts-public/main/app/index.html e leia o arquivo inteiro.
2. Apague só as duas linhas que carregam livros.js e demo.js. Elas são a demonstração.
3. Crie com esse arquivo um artefato novo, privado, com o título Blotts.
4. Declare no artefato as capacidades que o app usa: {"db": {"rules": [{"path": "", "read": "view", "write": "owner"}]}, "sample": {}}
   O banco guarda os livros e as metas, e só eu escrevo nele. O "sample" deixa o app pedir sugestões ao Claude.
5. Me passe o link.
```

O app abre zerado, e só você o vê. A busca de títulos e as sugestões de leitura funcionam nessa cópia e consomem o uso da sua conta. Os insights aparecem depois do primeiro livro.

## Só experimentar

[Abra a demonstração](https://gmcosta94.github.io/blotts-public/app/): não precisa instalar nada nem ter conta. Ou rode no seu computador:

```bash
python3 -m http.server 8000 --directory app
```

Abra `http://localhost:8000`. O que você mudar fica no seu navegador. Para sortear outra estante, troque a semente em `scripts/sortear_livros.py` e rode o script.

```
app/index.html   o app
app/demo.js      o substituto local da plataforma do Claude
app/livros.js    a estante sorteada (gerada)
logo/            a marca, em SVG e PNG
scripts/         o sorteio
```

Feito com o [Claude Code](https://claude.com/claude-code): eu defino o produto e reviso o que entra; o agente implementa e testa.
