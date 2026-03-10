from lexico import identificar_tokens
from parser import Parser

codigo_fuente = """
void main() {
    print(123);
    println(456);
}
"""

tokens = identificar_tokens(codigo_fuente)
parser = Parser(tokens)
arbol = parser.parsear()
codigo_asm = arbol.traducirAsm()

with open("codigo.asm", "w") as f:
    f.write(codigo_asm)

print("Archivo 'codigo.asm' generado.")