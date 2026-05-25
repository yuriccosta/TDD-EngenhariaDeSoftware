# CRUD de Clientes - Prática de TDD

Este projeto é uma atividade acadêmica para a disciplina de Engenharia de Software. O objetivo é demonstrar a aplicação da metodologia **Test-Driven Development (TDD)** no desenvolvimento de um CRUD simples em memória.

## Tecnologias Utilizadas
* **Linguagem:** Python 3
* **Framework de Testes:** `pytest`
* **Gerador de Documentação:** `pdoc`

## Como executar os testes
Os testes foram desenvolvidos seguindo o ciclo Red-Green-Refactor. Para validar a integridade do sistema, certifique-se de ter o pytest instalado:

```bash
pip install pytest
```

E execute o comando na raiz do projeto:

```bash
pytest test_client.py -v
```

## Como visualizar a documentação
O código-fonte possui documentação extraída via *docstrings*. Para gerar e visualizar a página HTML da documentação, instale o pdoc:

```bash
pip install pdoc
```

E execute o comando abaixo (um servidor local abrirá no seu navegador):

```bash
pdoc client.py
```