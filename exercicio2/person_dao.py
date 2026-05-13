import re


class PersonDAO:
    def isValidToInclude(self, p):
        erros = []
        partes = p.name.strip().split()
        if len(partes) < 2:
            erros.append("Nome deve conter ao menos 2 partes")
        else:
            for parte in partes:
                if not parte.isalpha():
                    erros.append("Nome deve conter apenas letras")
                    break
        if p.age < 1 or p.age > 200:
            erros.append("Idade deve estar entre 1 e 200")
        if not p.emails:
            erros.append("Person deve ter ao menos um email")
        else:
            for email in p.emails:
                if not re.match(r'^.+@.+\..+$', email.name):
                    erros.append("Email em formato invalido")
        return erros
