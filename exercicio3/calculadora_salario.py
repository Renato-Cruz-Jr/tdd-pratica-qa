from funcionario import Cargo


class CalculadoraSalario:
    @staticmethod
    def calcular_liquido(func):
        if func.salario_base == 0:
            return 0.0

        if func.cargo == Cargo.DESENVOLVEDOR:
            if func.salario_base >= 3000:
                return func.salario_base * 0.8
            return func.salario_base * 0.9

        if func.cargo == Cargo.DBA or func.cargo == Cargo.TESTADOR:
            if func.salario_base >= 2000:
                return func.salario_base * 0.75
            return func.salario_base * 0.85

        if func.cargo == Cargo.GERENTE:
            if func.salario_base >= 5000:
                return func.salario_base * 0.7
            return func.salario_base * 0.8

        raise ValueError(f"Cargo desconhecido: {func.cargo}")
