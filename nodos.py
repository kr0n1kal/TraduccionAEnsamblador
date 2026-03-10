class NodoAST:
    def traducirAsm(self): raise NotImplementedError()

class NodoFuncion(NodoAST):
    def __init__(self, tipo, nombre, parametros, cuerpo):
        self.tipo = tipo
        self.nombre = nombre
        self.parametros = parametros
        self.cuerpo = cuerpo

    def traducirAsm(self):
        seccion_data = "SECTION .data\n    newline db 0Ah\n"
        seccion_text = "\nSECTION .text\nglobal _start\n\n_start:\n"
        cuerpo_asm = ""
        datos_asm = ""
        for inst in self.cuerpo:
            if isinstance(inst, NodoPrint):
                codigo, dato = inst.traducirAsm()
                cuerpo_asm += codigo
                datos_asm += dato
        footer = "\n    mov ebx, 0\n    mov eax, 1\n    int 80h\n"
        funciones = """
strLen:
    push ebx
    mov ebx, eax
    mov eax, ebx
SigChar:
    cmp byte [eax], 0
    jz finConteo
    inc eax
    jmp SigChar
finConteo:
    sub eax, ebx
    pop ebx
    ret
"""
        return seccion_data + datos_asm + seccion_text + cuerpo_asm + footer + funciones

class NodoPrint(NodoAST):
    _contador = 0
    def __init__(self, contenido, nueva_linea):
        self.contenido = contenido
        self.nueva_linea = nueva_linea

    def traducirAsm(self):
        NodoPrint._contador += 1
        label = f"msg_{NodoPrint._contador}"
        valor = self.contenido.valor[1] if hasattr(self.contenido, 'valor') else "0"
        dato = f"    {label} db '{valor}', 0\n"
        asm = f"\n    mov eax, {label}\n"
        asm += "    call strLen\n"
        asm += "    mov edx, eax\n"
        asm += f"    mov ecx, {label}\n"
        asm += "    mov ebx, 1\n"
        asm += "    mov eax, 4\n"
        asm += "    int 80h\n"
        if self.nueva_linea:
            asm += "    mov edx, 1\n"
            asm += "    mov ecx, newline\n"
            asm += "    mov ebx, 1\n"
            asm += "    mov eax, 4\n"
            asm += "    int 80h\n"
        return asm, dato

class NodoNumero(NodoAST):
    def __init__(self, valor):
        self.valor = valor

class NodoIdentificador(NodoAST):
    def __init__(self, nombre):
        self.nombre = nombre