# Colégio UNASP-EC
# Turma 2° BTI
# Disciplina: POO
# Aluno(a): Maria Fernanda Muniz Fonseca
# Data de criação: 25/05/2026

# Classe Livro
class Livro:
    
    # Método construtor da classe Livro
    def __init__(self, titulo, autor):
        self.__titulo = titulo  # Armazena o título do livro de forma privada
        self.__autor = autor    # Armazena o autor do livro de forma privada

    # Getter para retornar o título do livro
    def get_titulo(self):
        return self.__titulo

    # Getter para retornar o autor do livro
    def get_autor(self):
        return self.__autor


# Classe Usuario
class Usuario:
    
    # Método construtor da classe Usuario
    def __init__(self, nome, matricula):
        self.__nome = nome              # Armazena o nome do usuário de forma privada
        self.__matricula = matricula    # Armazena a matrícula do usuário de forma privada

    # Getter para retornar o nome do usuário
    def get_nome(self):
        return self.__nome

    # Getter para retornar a matrícula do usuário
    def get_matricula(self):
        return self.__matricula


# Classe Emprestimo
class Emprestimo:
    
    # Método construtor da classe Emprestimo
    def __init__(self, usuario, livro):
        self.__usuario = usuario    # Recebe um objeto da classe Usuario
        self.__livro = livro        # Recebe um objeto da classe Livro
        self.__status = "Ativo"     # Define o status inicial do empréstimo

    # Método para exibir o recibo do empréstimo
    def exibir_recibo(self):
        print("===== RECIBO DE EMPRÉSTIMO =====")
        
        # Exibe os dados do usuário utilizando getters
        print(f"Usuário: {self.__usuario.get_nome()}")
        print(f"Matrícula: {self.__usuario.get_matricula()}")
        
        # Exibe os dados do livro utilizando getters
        print(f"Livro: {self.__livro.get_titulo()}")
        print(f"Autor: {self.__livro.get_autor()}")
        
        # Exibe o status do empréstimo
        print(f"Status do Empréstimo: {self.__status}")
        
        print("================================")


# ==============================
# TESTE DO SISTEMA
# ==============================

# Cria um objeto da classe Usuario
usuario1 = Usuario("Maria Fernanda", "2026001")

# Cria um objeto da classe Livro
livro1 = Livro("Dom Casmurro", "Machado de Assis")

# Cria um objeto da classe Emprestimo
emprestimo1 = Emprestimo(usuario1, livro1)

# Exibe o recibo do empréstimo no terminal
emprestimo1.exibir_recibo()