# Atividade Prática de TDD — Test Driven Development

**Disciplina:** QA — Garantia de Qualidade de Software  
**Curso:** DSM 6º Semestre  
**Linguagem:** Python + pytest  
**Data:** 12/05/2026  
**Repositório GItHub:** [Renato-Cruz-Jr/tdd-pratica-qa](https://github.com/Renato-Cruz-Jr/tdd-pratica-qa)

---

## Procedimentos de Build e Test Execution

### Pré-requisitos

- Python 3.13+
- pip
- Git

### Download e Configuração Local (Setup)

1. Clone o repositório para a sua máquina:
   ```bash
   git clone https://github.com/Renato-Cruz-Jr/tdd-pratica-qa.git
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd tdd-pratica-qa
   ```
3. (Opcional, mas recomendado) Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   
   # Para ativar no Windows:
   .venv\Scripts\activate
   
   # Para ativar no Linux/Mac:
   source .venv/bin/activate
   ```

### Instalação das dependências

```bash
pip install -r requirements.txt
```

### Execução dos testes

```bash
# Todos os testes
pytest -v

# Testes com cobertura (terminal)
pytest --cov=. --cov-report=term-missing

# Testes com cobertura (HTML — abre htmlcov/index.html)
pytest --cov=. --cov-report=html
```

---

## Exercício 1 — Triângulo

### Descrição

Classe `Triangulo` com método estático `classificar(l1, l2, l3)` que retorna:
- `"equilatero"` — três lados iguais
- `"isosceles"` — dois lados iguais
- `"escaleno"` — três lados diferentes
- `"invalido"` — não forma um triângulo (lado ≤ 0 ou soma de dois lados ≤ terceiro)

### Casos de Teste

| Teste | Entrada | Esperado |
|-------|---------|----------|
| `test_escaleno_valido` | (3, 4, 5) | escaleno |
| `test_isosceles_valido` | (3, 3, 5) | isosceles |
| `test_isosceles_permutacoes[3-3-5]` | (3, 3, 5) | isosceles |
| `test_isosceles_permutacoes[3-5-3]` | (3, 5, 3) | isosceles |
| `test_isosceles_permutacoes[5-3-3]` | (5, 3, 3) | isosceles |
| `test_equilatero_valido` | (3, 3, 3) | equilatero |
| `test_valor_zero` | (0, 1, 2) | invalido |
| `test_valor_negativo` | (-1, 2, 3) | invalido |
| `test_soma_igual_terceiro[1-2-3]` | (1, 2, 3) | invalido |
| `test_soma_igual_terceiro[1-3-2]` | (1, 3, 2) | invalido |
| `test_soma_igual_terceiro[3-1-2]` | (3, 1, 2) | invalido |
| `test_soma_menor_terceiro[1-2-5]` | (1, 2, 5) | invalido |
| `test_soma_menor_terceiro[1-5-2]` | (1, 5, 2) | invalido |
| `test_soma_menor_terceiro[5-1-2]` | (5, 1, 2) | invalido |
| `test_todos_zeros` | (0, 0, 0) | invalido |

**Total: 15 testes · Cobertura: 100%** (`triangulo.py`)

```
Name                        Stmts   Miss  Cover
-------------------------------       ------  -----
exercicio1\triangulo.py              15      0   100%
```

### Cobertura por teste

| Teste | Linhas exercitadas em `triangulo.py` |
|-------|--------------------------------------|
| test_escaleno_valido | 11, 13, 14 (valido + escaleno) |
| test_isosceles_valido | 11, 13, 12 (valido + isosceles) |
| test_isosceles_permutacoes[3-3-5] | 11, 13, 12 |
| test_isosceles_permutacoes[3-5-3] | 11, 13, 12 |
| test_isosceles_permutacoes[5-3-3] | 11, 13, 12 |
| test_equilatero_valido | 11, 12 (valido + equilatero) |
| test_valor_zero | 7-9, 11 (invalido: lado ≤ 0) |
| test_valor_negativo | 7-9, 11 |
| test_soma_igual_terceiro[1-2-3] | 7-9, 10-11 (invalido: soma igual) |
| test_soma_igual_terceiro[1-3-2] | 7-9, 10-11 |
| test_soma_igual_terceiro[3-1-2] | 7-9, 10-11 |
| test_soma_menor_terceiro[1-2-5] | 7-9, 10-11 (invalido: soma menor) |
| test_soma_menor_terceiro[1-5-2] | 7-9, 10-11 |
| test_soma_menor_terceiro[5-1-2] | 7-9, 10-11 |
| test_todos_zeros | 7-9, 11 |

---

## Exercício 2 — Person + Email + PersonDAO

### Descrição

Validação de objetos `Person` através do método `isValidToInclude(p: Person) -> list[str]` na classe `PersonDAO`.

**Regras de validação:**

| # | Regra | Mensagem de erro |
|---|-------|------------------|
| 1 | Nome deve ter ≥ 2 partes | `"Nome deve conter ao menos 2 partes"` |
| 2 | Cada parte do nome deve conter apenas letras | `"Nome deve conter apenas letras"` |
| 3 | Idade entre 1 e 200 | `"Idade deve estar entre 1 e 200"` |
| 4 | Person deve ter ≥ 1 Email | `"Person deve ter ao menos um email"` |
| 5 | Email deve seguir `___@___.___` | `"Email em formato invalido"` |

### Casos de Teste

| Teste | Cenário | Erros esperados |
|-------|---------|-----------------|
| `test_person_valida_retorna_lista_vazia` | Person válida | 0 erros |
| `test_nome_com_uma_parte` | "Joao" | Nome ≥ 2 partes |
| `test_nome_com_caracteres_especiais` | "Ren@to Santos" | Nome só letras |
| `test_idade_menor_que_1` | idade = 0 | Idade 1-200 |
| `test_idade_maior_que_200` | idade = 201 | Idade 1-200 |
| `test_sem_emails` | emails = [] | Person deve ter email |
| `test_email_formato_invalido[invalido]` | sem @ | Email formato |
| `test_email_formato_invalido[sem_arroba.com]` | sem @ | Email formato |
| `test_email_formato_invalido[@dominio.com]` | vazio antes @ | Email formato |
| `test_email_formato_invalido[usuario@]` | vazio depois @ | Email formato |
| `test_email_formato_invalido[usuario@dominio]` | sem .depois @ | Email formato |
| `test_multiplos_erros_simultaneos` | nome 1 parte, idade 0, sem emails | ≥ 3 erros |

**Total: 12 testes (5 parametrizações) · Cobertura: 100%** (`person_dao.py`)

```
Name                        Stmts   Miss  Cover
-------------------------------       ------  -----
exercicio2\person_dao.py              19      0   100%
```

### Cobertura por teste

| Teste | Linhas exercitadas em `person_dao.py` |
|-------|---------------------------------------|
| test_person_valida_retorna_lista_vazia | 6, 7, 9 (nome ok → 10-11 pulado), 14 (idade ok pulado), 16 (emails ok), 17-19 (email valido regex passa) |
| test_nome_com_uma_parte | 7-9 (len < 2) |
| test_nome_com_caracteres_especiais | 7, 10-12 (isalpha false) |
| test_idade_menor_que_1 | 7, 9, 14 (age < 1) |
| test_idade_maior_que_200 | 7, 9, 14 (age > 200) |
| test_sem_emails | 7, 9, 14, 16 (not emails) |
| test_email_formato_invalido[*] | 7, 9, 14, 16, 17-19 (regex fail) |
| test_multiplos_erros_simultaneos | 7-9, 14, 16 |

---

## Exercício 3 — Calculadora de Salário

### Descrição

Classe `CalculadoraSalario` com método `calcular_liquido(func: Funcionario) -> float` que aplica descontos conforme cargo e faixa salarial.

### Regras de Desconto

| Cargo | Salário ≥ | Alíquota | Salário < | Alíquota |
|-------|-----------|----------|-----------|----------|
| DESENVOLVEDOR | R$ 3.000,00 | 20% | R$ 3.000,00 | 10% |
| DBA | R$ 2.000,00 | 25% | R$ 2.000,00 | 15% |
| TESTADOR | R$ 2.000,00 | 25% | R$ 2.000,00 | 15% |
| GERENTE | R$ 5.000,00 | 30% | R$ 5.000,00 | 20% |

### Casos de Teste

| Teste | Cargo | Salário | Líquido |
|-------|-------|---------|---------|
| `test_desenvolvedor_salario_alto` | DESENVOLVEDOR | 3000,00 | 2400,00 |
| `test_desenvolvedor_salario_baixo` | DESENVOLVEDOR | 2999,99 | 2699,99 |
| `test_dba_salario_alto` | DBA | 2000,00 | 1500,00 |
| `test_dba_salario_baixo` | DBA | 1999,99 | 1699,99 |
| `test_testador_salario_alto` | TESTADOR | 2000,00 | 1500,00 |
| `test_testador_salario_baixo` | TESTADOR | 1999,99 | 1699,99 |
| `test_gerente_salario_alto` | GERENTE | 5000,00 | 3500,00 |
| `test_gerente_salario_baixo` | GERENTE | 4999,99 | 3999,99 |
| `test_salario_zero` | DESENVOLVEDOR | 0,00 | 0,00 |
| `test_cargo_desconhecido` | (string "INVALIDO") | 1000,00 | levanta ValueError |

**Total: 10 testes · Cobertura: 100%** (`calculadora_salario.py`)

```
Name                            Stmts   Miss  Cover
-------------------------------       ------  -----
exercicio3\calculadora_salario.py     19      0   100%
```

### Cobertura por teste

| Teste | Linhas exercitadas em `calculadora_salario.py` |
|-------|------------------------------------------------|
| test_desenvolvedor_salario_alto | 7, 10-12 |
| test_desenvolvedor_salario_baixo | 7, 10-11, 13 |
| test_dba_salario_alto | 7, 10, 15-17 |
| test_dba_salario_baixo | 7, 10, 15-16, 18 |
| test_testador_salario_alto | 7, 10, 15-17 |
| test_testador_salario_baixo | 7, 10, 15-16, 18 |
| test_gerente_salario_alto | 7, 10, 15, 20-22 |
| test_gerente_salario_baixo | 7, 10, 15, 20-21, 23 |
| test_salario_zero | 7-8 |
| test_cargo_desconhecido | 7, 10, 15, 20, 25 |

---

## Resultado Final

```
============================= 37 passed in 0.64s ==============================

Name                                     Stmts   Miss  Cover
--------------------------------------------------------------
exercicio1\test_triangulo.py                24      0   100%
exercicio1\triangulo.py                     15      0   100%
exercicio2\email_model.py                    4      0   100%
exercicio2\person.py                         6      0   100%
exercicio2\person_dao.py                    19      0   100%
exercicio2\test_person_dao.py               51      0   100%
exercicio3\calculadora_salario.py           19      0   100%
exercicio3\funcionario.py                   12      0   100%
exercicio3\test_calculadora_salario.py      35      0   100%
--------------------------------------------------------------
TOTAL                                      185      0   100%
```

**37 testes · 100% de cobertura geral · 0 falhas**
