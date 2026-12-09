# ⚔️ Sistema de Batalha RPG em Python

Projeto de terminal que simula batalhas entre personagens. Foi desenvolvido para praticar Programação Orientada a Objetos em Python, utilizando uma classe abstrata como base para diferentes tipos de personagens.

## 🖥️ Demonstração visual

A imagem abaixo é uma **representação ilustrativa** da interface de terminal e das funcionalidades do projeto; não é uma captura real de uma execução.

![Demonstração ilustrativa](assets/demo-batalha-rpg.svg)

## ✨ Funcionalidades

- Criação de personagens do tipo Guerreiro e Mago.
- Ataques com dano gerado aleatoriamente.
- Escolha aleatória do golpe utilizado.
- Redução da vida do personagem atingido.
- Limite mínimo de zero pontos de vida ao receber dano.
- Recuperação de vida com valores aleatórios.
- Mensagens coloridas no terminal com a biblioteca Rich.

## 🧰 Tecnologias e conceitos

- **Python 3**
- **Programação Orientada a Objetos (POO)**
- **Herança** — Guerreiro e Mago reutilizam a estrutura de Personagem.
- **Classe abstrata (ABC)** — define o método de cura que as subclasses implementam.
- **Sobrescrita de métodos** — cada tipo de personagem apresenta sua própria mensagem de cura.
- **Módulos e imports** — separação entre a execução e as classes.
- **Rich** — formatação das mensagens no terminal.

## 📁 Estrutura do projeto

```text
sistema-de-batalha-rpg/
├── main.py        # Criação dos personagens e sequência de ações
├── personagem.py  # Classe base e subclasses
├── requirements.txt # Dependências do projeto
└── README.md        # Documentação do projeto
```

## ▶️ Como executar

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Clone o repositório:

```bash
git clone https://github.com/thiagobgmartins07-source/sistema-de-batalha-rpg.git
```

3. Entre na pasta:

```bash
cd sistema-de-batalha-rpg
```

4. Instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

5. Execute:

```bash
python main.py
```

No Windows, se necessário, utilize `py main.py`.

## 📦 Dependências

As bibliotecas externas utilizadas pelo projeto estão listadas em `requirements.txt`. Para instalar todas de uma vez, execute `pip install -r requirements.txt`.

## 🧠 Conceitos praticados

Este projeto foi utilizado para exercitar a criação de classes, atributos e métodos, herança, classes abstratas com `ABC`, sobrescrita de métodos e organização de código em módulos.

## 👨‍💻 Autor

**Thiago Borges**

- [GitHub](https://github.com/thiagobgmartins07-source)
- [LinkedIn](https://www.linkedin.com/in/thiago-bg-mts/)
