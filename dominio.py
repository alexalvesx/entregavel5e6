from datetime import date


class Livro:
    def __init__(self, titulo, autor, ano):
        if not titulo:
            raise ValueError("Titulo e obrigatorio")

        if not autor:
            raise ValueError("Autor e obrigatorio")

        self.titulo = titulo
        self.autor = autor
        self.ano = ano  # dispara o setter abaixo, que valida

    # @property faz método ser lido como se fosse atributo: livro.ano
    @property
    def ano(self):
        return self._ano

    # o setter roda em TODA atribuição: no construtor e depois dele
    @ano.setter
    def ano(self, valor):
        if valor < 1450 or valor > date.today().year:
            raise ValueError(f"Ano invalido: {valor}")
        self._ano = valor

    def descricao(self):
        return f"{self.titulo} - {self.autor} ({self.ano})"

    # __str__ é o que print() procura quando recebe objeto
    def __str__(self):
        return self.descricao()

    def idade(self):
        return date.today().year - self.ano

    def e_classico(self):
        return self.idade() > 100


# segunda classe do sistema, no mesmo arquivo
class Usuario:
    def __init__(self, nome, matricula):
        if not nome:
            raise ValueError("Nome e obrigatorio")
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f"{self.nome} ({self.matricula})"


class Emprestimo:
    def __init__(self, livro, usuario, data):
        self.livro = livro      # um objeto Livro INTEIRO, não o título
        self.usuario = usuario  # um objeto Usuario INTEIRO
        self.data = data
        self.devolvido = False  # nasce em aberto, sempre

    # a regra do negócio mora aqui dentro, não na tela
    def devolver(self):
        if self.devolvido:
            raise ValueError("Este emprestimo ja foi devolvido")
        self.devolvido = True

    def __str__(self):
        estado = "devolvido" if self.devolvido else "em aberto"
        return f"{self.livro.titulo} -> {self.usuario.nome} ({estado})"


if __name__ == "__main__":
    # 1. Um livro criado e impresso com print(livro) - sem .descricao()
    livro = Livro("Dom Casmurro", "Machado de Assis", 1899)
    print(livro)

    # 2. Uma tentativa de livro.ano = 3000 sendo barrada
    try:
        livro.ano = 3000
    except ValueError as erro:
        print(erro)

    # 3. Um usuario e um emprestimo criados, e o emprestimo impresso
    ana = Usuario("Ana Souza", "2026001")
    emp = Emprestimo(livro, ana, "20/08/2026")
    print(emp)

    # 4. Um emp.livro.autor - navegando de um objeto para o outro
    print(emp.livro.autor)
    print(emp.usuario.matricula)

    # 5. Uma devolucao, e a segunda devolucao sendo recusada
    emp.devolver()
    print(emp)
    emp.devolver()  # quebra de propósito: ValueError
