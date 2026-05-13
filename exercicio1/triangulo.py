class Triangulo:
    @staticmethod
    def _eh_valido(l1, l2, l3):
        if l1 <= 0 or l2 <= 0 or l3 <= 0:
            return False
        return (l1 + l2 > l3) and (l1 + l3 > l2) and (l2 + l3 > l1)

    @staticmethod
    def classificar(l1, l2, l3):
        if not Triangulo._eh_valido(l1, l2, l3):
            return "invalido"
        if l1 == l2 == l3:
            return "equilatero"
        if l1 == l2 or l1 == l3 or l2 == l3:
            return "isosceles"
        return "escaleno"
