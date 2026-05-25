import pytest
from client import Cliente, GerenciadorClientes

@pytest.fixture
def gerenciador():
    """Fixture do pytest para fornecer um gerenciador limpo antes de cada teste."""
    return GerenciadorClientes()

def test_adicionar_cliente_com_sucesso(gerenciador):
    """Testa a criação (Create) de um cliente."""
    cliente = Cliente(nome="João Silva", email="joao@email.com", cpf="12345678900")
    gerenciador.adicionar(cliente)
    
    assert len(gerenciador.listar_todos()) == 1
    assert gerenciador.buscar("12345678900").nome == "João Silva"

def test_adicionar_cliente_com_cpf_duplicado(gerenciador):
    """Testa a regra de negócio que impede CPFs duplicados."""
    cliente1 = Cliente(nome="João Silva", email="joao@email.com", cpf="12345678900")
    cliente2 = Cliente(nome="Maria Souza", email="maria@email.com", cpf="12345678900")
    
    gerenciador.adicionar(cliente1)
    
    # O teste espera que o sistema levante um ValueError ao tentar adicionar o cliente2
    with pytest.raises(ValueError, match="CPF já cadastrado"):
        gerenciador.adicionar(cliente2)

def test_buscar_cliente_inexistente(gerenciador):
    """Testa a leitura (Read) de um cliente que não existe."""
    resultado = gerenciador.buscar("00000000000")
    assert resultado is None

def test_atualizar_email_do_cliente(gerenciador):
    """Testa a atualização (Update) dos dados do cliente."""
    cliente = Cliente(nome="João Silva", email="joao@email.com", cpf="12345678900")
    gerenciador.adicionar(cliente)
    
    gerenciador.atualizar("12345678900", novo_email="joao_novo@email.com")
    cliente_atualizado = gerenciador.buscar("12345678900")
    
    assert cliente_atualizado.email == "joao_novo@email.com"

def test_remover_cliente(gerenciador):
    """Testa a exclusão (Delete) de um cliente."""
    cliente = Cliente(nome="João Silva", email="joao@email.com", cpf="12345678900")
    gerenciador.adicionar(cliente)
    
    gerenciador.remover("12345678900")
    
    assert len(gerenciador.listar_todos()) == 0
    assert gerenciador.buscar("12345678900") is None