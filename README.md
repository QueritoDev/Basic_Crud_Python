# 📚 Sistema de Gerenciamento de Biblioteca

## 1. Nome do Projeto
**Gerenciamento de Biblioteca com Raylib**

## 2. Descrição e Objetivo do Sistema
Este é um sistema CRUD (Create, Read, Update, Delete) básico desenvolvido em Python com interface gráfica. O objetivo principal é gerenciar o acervo de uma biblioteca, permitindo cadastrar, visualizar, editar e excluir livros de forma simples e intuitiva. Toda a interface foi construída utilizando a biblioteca gráfica Raylib, proporcionando uma experiência visual fluida sem a necessidade de menus de terminal.

## 3. Problema que o Sistema Busca Resolver
Muitas bibliotecas de pequeno porte ou acervos pessoais ainda utilizam métodos ultrapassados de controle, como anotações em papel ou planilhas desorganizadas. Isso dificulta a busca por informações, a atualização de dados e a remoção de itens obsoletos. Este sistema resolve esse problema ao oferecer uma interface visual amigável para manter um catálogo de livros sempre atualizado e de fácil navegação.

## 4. Nome dos Integrantes da Equipe
* Alyson Silva
* Maria Virginea

## 5. Tecnologias Utilizadas
* **Linguagem:** Python
* **Interface Gráfica:** Raylib (via binding `raylibpy`)
* **Armazenamento de Dados:** Arquivo JSON (`json` do Python)
* **Controle de Versão:** Git e GitHub

## 6. Funcionalidades Implementadas
* **Menu Principal:** Navegação centralizada com botões para todas as ações do sistema.
* **Cadastrar Livro:** Formulário para inserir Título, Autor, Editora e Ano de publicação.
* **Listar Livros:** Exibição de todos os livros cadastrados, com paginação para navegar por acervos maiores.
* **Selecionar e Remover:** Possibilidade de selecionar um livro na lista e removê-lo do acervo.
* **Editar Livro:** Ao selecionar um livro na listagem, é possível abrir uma tela de edição para atualizar suas informações.
* **Validação Simples:** O sistema impede o cadastro sem título e garante que o "Ano" seja um número.

## 7. Instruções para Instalação e Execução

### Pré-requisitos
* Ter o Python instalado na máquina (versão 3.8 ou superior).
* Ter o pacote `raylibpy` instalado.

### Passo a passo
1. Clone o repositório do projeto:
   ```bash
   git clone https://github.com/seu-usuario/nome-do-repositorio.git
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd nome-do-repositorio
   ```
3. (Opcional) Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   ```
4. Instale a dependência gráfica:
   ```bash
   pip install raylibpy
   ```
5. Execute o sistema:
   ```bash
   python main.py
   ```

## 8. Explicação sobre o Armazenamento dos Dados
O sistema não utiliza um banco de dados relacional tradicional (como MySQL ou SQLite). Em vez disso, os dados são persistidos em um arquivo local chamado **`dados.json`**.
* Cada livro é armazenado como um objeto (dicionário) com as chaves `titulo`, `autor`, `editora` e `ano`.
* Os livros ficam dentro de uma lista (array) no arquivo JSON.
* A manipulação do arquivo é feita pelo módulo `banco.py`, que contém funções para ler (`json.load`) e salvar (`json.dump`) as alterações de forma segura e formatada, garantindo a preservação de acentos (UTF-8).
* Caso o arquivo não exista na primeira execução, o sistema cria automaticamente uma lista vazia para iniciar o acervo.

## 9. Exemplos de Utilização do Sistema
1. **Inserindo um livro:**
   * No Menu Principal, clique em **Cadastrar**.
   * Preencha os campos (ex: Título: *Dom Casmurro*, Autor: *Machado de Assis*, Editora: *Garnier*, Ano: *1899*).
   * Clique em **Salvar**. O sistema exibirá a mensagem visual e voltará ao menu.
2. **Buscando e Editando:**
   * No Menu Principal, clique em **Listar**.
   * Navegue pelas páginas usando as setas **< Ant** e **Prox >**.
   * Clique sobre o livro desejado. O livro ficará verde.
   * Clique em **Editar**. Altere o campo desejado e clique em **Salvar**.
3. **Removendo um livro:**
   * Na tela **Listar**, clique no livro que deseja apagar.
   * O botão vermelho **Remover** aparecerá no canto inferior direito.
   * Clique nele para deletar o livro.

## 10. Imagens ou Capturas de Tela

**Tela Principal (Menu):**
![Menu Principal](https://ibb.co/tP4RF66d)
<img width="1280" height="720" alt="menu_inicial" src="https://github.com/user-attachments/assets/b422f1c5-a099-4ab3-afff-0ae047c6b640" />
<img width="1280" height="720" alt="editar_livros" src="https://github.com/user-attachments/assets/ee6b04ac-78d3-4b82-bd49-da44537352fd" />
<img width="1280" height="720" alt="lista_livros" src="https://github.com/user-attachments/assets/2d923460-77ad-43bf-a982-3ce3e4e1f611" />
<img width="798" height="479" alt="cadastro_livros" src="https://github.com/user-attachments/assets/5d30d539-b9e8-4f27-8e65-571505b7c758" />
**Tela de Cadastro:**
![Tela de Cadastro](https://ibb.co/LD7K1pMk)

**Tela de Listagem de Livros:**
![Tela de Listagem](https://ibb.co/vx2WNZC0)

**Tela de Editar Livro:**
![Tela de Editar](https://ibb.co/sJqMw6By)

---
*Projeto desenvolvido como requisito acadêmico para a disciplina de Linguagem de Programação.*
