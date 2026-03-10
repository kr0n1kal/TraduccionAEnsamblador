from nodos import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consumir(self, tipo=None, valor=None):
        tok = self.actual()
        if tok and (tipo is None or tok[0] == tipo) and (valor is None or tok[1] == valor):
            self.pos += 1
            return tok
        raise SyntaxError(f"Error: se esperaba {tipo}, se obtuvo {tok}")

    def parsear(self):
        return self.funcion()

    def funcion(self):
        self.consumir('KEYWORD')
        nom = self.consumir('IDENTIFIER')
        self.consumir('DELIMITER', '(')
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', '{')
        cuerpo = self.cuerpo()
        self.consumir('DELIMITER', '}')
        return NodoFuncion(None, nom, [], cuerpo)

    def cuerpo(self):
        insts = []
        while self.actual() and self.actual()[1] != '}':
            val = self.actual()[1]
            if val in ['print', 'println']:
                insts.append(self.parsear_print())
            else:
                self.pos += 1
        return insts

    def parsear_print(self):
        tok = self.consumir('KEYWORD')
        self.consumir('DELIMITER', '(')
        cont = self.primario()
        self.consumir('DELIMITER', ')')
        self.consumir('DELIMITER', ';')
        return NodoPrint(cont, tok[1] == 'println')

    def primario(self):
        tok = self.actual()
        if tok[0] == 'NUMBER': return NodoNumero(self.consumir('NUMBER'))
        if tok[0] == 'IDENTIFIER': return NodoIdentificador(self.consumir('IDENTIFIER'))
        raise SyntaxError(f"Token inesperado: {tok}")