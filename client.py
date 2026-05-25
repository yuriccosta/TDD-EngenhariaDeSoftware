"""
Módulo responsável por gerenciar as entidades de Cliente.
Fornece um CRUD em memória para demonstração da metodologia TDD.
"""

class Cliente:
    """
    Representa um cliente no sistema.
    """
    def __init__(self, nome: str, email: str, cpf: str):
        self.nome = nome
        self.email = email
        self.cpf = cpf

class GerenciadorClientes:
    """
    Gerencia as operações de CRUD para a entidade Cliente utilizando
    um dicionário em memória onde a chave é o CPF.
    """
    def __init__(self):
        self._clientes = {}

    def adicionar(self, cliente: Cliente) -> None:
        """
        Adiciona um novo cliente ao sistema.

        Args:
            cliente (Cliente): A instância do cliente a ser adicionada.

        Raises:
            ValueError: Se o CPF do cliente já estiver cadastrado.
        """
        if cliente.cpf in self._clientes:
            raise ValueError("CPF já cadastrado.")
        self._clientes[cliente.cpf] = cliente

    def buscar(self, cpf: str) -> Cliente | None:
        """
        Busca um cliente específico pelo seu CPF.

        Args:
            cpf (str): O CPF do cliente desejado.

        Returns:
            Cliente ou None: Retorna a instância do Cliente se encontrado, ou None caso contrário.
        """
        return self._clientes.get(cpf)

    def atualizar(self, cpf: str, novo_email: str) -> None:
        """
        Atualiza o email de um cliente existente.

        Args:
            cpf (str): O CPF do cliente a ser atualizado.
            novo_email (str): O novo endereço de email.

        Raises:
            ValueError: Se o cliente não for encontrado.
        """
        if cpf not in self._clientes:
            raise ValueError("Cliente não encontrado.")
        self._clientes[cpf].email = novo_email

    def remover(self, cpf: str) -> None:
        """
        Remove um cliente do sistema.

        Args:
            cpf (str): O CPF do cliente a ser removido.

        Raises:
            ValueError: Se o cliente não for encontrado.
        """
        if cpf not in self._clientes:
            raise ValueError("Cliente não encontrado.")
        del self._clientes[cpf]

    def listar_todos(self) -> list[Cliente]:
        """
        Lista todos os clientes cadastrados.

        Returns:
            list: Uma lista contendo todas as instâncias de Cliente cadastradas.
        """
        return list(self._clientes.values())