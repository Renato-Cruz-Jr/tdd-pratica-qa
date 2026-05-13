import pytest
from person import Person
from email_model import Email
from person_dao import PersonDAO


class TestPersonDAO:
    def test_person_valida_retorna_lista_vazia(self):
        dao = PersonDAO()
        emails = [Email(1, "joao@email.com")]
        p = Person(1, "Joao Silva", 25, emails)
        assert dao.isValidToInclude(p) == []

    def test_nome_com_uma_parte(self):
        dao = PersonDAO()
        emails = [Email(1, "joao@email.com")]
        p = Person(1, "Joao", 25, emails)
        erros = dao.isValidToInclude(p)
        assert any("Nome" in erro for erro in erros)

    def test_nome_com_caracteres_especiais(self):
        dao = PersonDAO()
        emails = [Email(1, "joao@email.com")]
        p = Person(1, "Ren@to Santos", 25, emails)
        erros = dao.isValidToInclude(p)
        assert any("letras" in erro.lower() for erro in erros)

    def test_idade_menor_que_1(self):
        dao = PersonDAO()
        emails = [Email(1, "joao@email.com")]
        p = Person(1, "Joao Silva", 0, emails)
        erros = dao.isValidToInclude(p)
        assert any("Idade" in erro for erro in erros)

    def test_idade_maior_que_200(self):
        dao = PersonDAO()
        emails = [Email(1, "joao@email.com")]
        p = Person(1, "Joao Silva", 201, emails)
        erros = dao.isValidToInclude(p)
        assert any("Idade" in erro for erro in erros)

    def test_sem_emails(self):
        dao = PersonDAO()
        p = Person(1, "Joao Silva", 25, [])
        erros = dao.isValidToInclude(p)
        assert any("Email" in erro or "email" in erro for erro in erros)

    @pytest.mark.parametrize("email_name", [
        "invalido",
        "sem_arroba.com",
        "@dominio.com",
        "usuario@",
        "usuario@dominio",
    ])
    def test_email_formato_invalido(self, email_name):
        dao = PersonDAO()
        emails = [Email(1, email_name)]
        p = Person(1, "Joao Silva", 25, emails)
        erros = dao.isValidToInclude(p)
        assert any("formato" in erro.lower() for erro in erros)

    def test_multiplos_erros_simultaneos(self):
        dao = PersonDAO()
        p = Person(1, "Invalido", 0, [])
        erros = dao.isValidToInclude(p)
        assert len(erros) >= 3
