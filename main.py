"""Calculadora simples com interface gráfica (Tkinter).

Execute com:  python main.py
"""

import ast
import operator
import tkinter as tk

# ---------------------------------------------------------------------------
# Avaliação segura de expressões (sem usar eval)
# ---------------------------------------------------------------------------
OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def avaliar(expressao: str) -> float:
    """Avalia uma expressão aritmética de forma segura."""

    def _eval(no):
        if isinstance(no, ast.Expression):
            return _eval(no.body)
        if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
            return no.value
        if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](_eval(no.left), _eval(no.right))
        if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES:
            return OPERADORES[type(no.op)](_eval(no.operand))
        raise ValueError("Expressão inválida")

    expressao = expressao.replace("×", "*").replace("÷", "/").replace(",", ".")
    return _eval(ast.parse(expressao, mode="eval"))


def formatar(valor: float) -> str:
    """Remove o '.0' de resultados inteiros e limita casas decimais."""
    if isinstance(valor, float) and valor.is_integer():
        valor = int(valor)
    if isinstance(valor, float):
        return f"{valor:.10g}"
    return str(valor)


# ---------------------------------------------------------------------------
# Interface
# ---------------------------------------------------------------------------
COR_FUNDO = "#1e1e1e"
COR_DISPLAY = "#2d2d2d"
COR_NUMERO = "#3a3a3a"
COR_OPERADOR = "#ff9500"
COR_FUNCAO = "#a5a5a5"
COR_TEXTO = "#ffffff"

BOTOES = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["±", "0", ",", "="],
]


class Calculadora(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.configure(bg=COR_FUNDO, padx=10, pady=10)
        self.resizable(False, False)

        self.expressao = ""
        self.resultado_exibido = False

        # Linha de histórico (expressão anterior) e display principal
        self.historico = tk.StringVar()
        self.display = tk.StringVar(value="0")

        tk.Label(self, textvariable=self.historico, anchor="e", bg=COR_FUNDO,
                 fg=COR_FUNCAO, font=("Helvetica", 12)).grid(
            row=0, column=0, columnspan=4, sticky="ew", padx=4)
        tk.Label(self, textvariable=self.display, anchor="e", bg=COR_DISPLAY,
                 fg=COR_TEXTO, font=("Helvetica", 28, "bold"), padx=10, pady=12,
                 width=12).grid(row=1, column=0, columnspan=4, sticky="ew",
                                padx=4, pady=(0, 10))

        for i, linha in enumerate(BOTOES):
            for j, texto in enumerate(linha):
                self._criar_botao(texto, i + 2, j)

        self._configurar_teclado()

    # -- construção ---------------------------------------------------------
    def _criar_botao(self, texto, linha, coluna):
        if texto in "÷×-+=":
            cor, fg = COR_OPERADOR, COR_TEXTO
        elif texto in ("C", "⌫", "%", "±"):
            cor, fg = COR_FUNCAO, "#000000"
        else:
            cor, fg = COR_NUMERO, COR_TEXTO

        tk.Button(self, text=texto, command=lambda t=texto: self.clicar(t),
                  bg=cor, fg=fg, activebackground=cor, activeforeground=fg,
                  font=("Helvetica", 18), width=4, height=2, bd=0,
                  relief="flat", cursor="hand2").grid(
            row=linha, column=coluna, padx=4, pady=4, sticky="nsew")

    def _configurar_teclado(self):
        mapa = {"*": "×", "/": "÷", ".": ",", "Return": "=", "KP_Enter": "=",
                "BackSpace": "⌫", "Escape": "C", "Delete": "C"}

        def tecla(evento):
            chave = evento.keysym if evento.keysym in mapa else evento.char
            chave = mapa.get(chave, chave)
            if chave and (chave.isdigit() or chave in "+-×÷%,=⌫C"):
                self.clicar(chave)

        self.bind("<Key>", tecla)

    # -- lógica -------------------------------------------------------------
    def clicar(self, tecla):
        if tecla == "C":
            self.expressao = ""
            self.historico.set("")
        elif tecla == "⌫":
            self.expressao = "" if self.resultado_exibido else self.expressao[:-1]
        elif tecla == "=":
            self._calcular()
            return
        elif tecla == "±":
            self._inverter_sinal()
        elif tecla == "%":
            self._porcentagem()
        else:
            self._adicionar(tecla)

        self.resultado_exibido = False
        self.display.set(self.expressao or "0")

    def _adicionar(self, tecla):
        operadores = "+-×÷"
        # Após um resultado, um número inicia nova conta; um operador continua.
        if self.resultado_exibido and tecla not in operadores:
            self.expressao = ""
        if tecla in operadores:
            if not self.expressao and tecla != "-":
                self.expressao = "0"
            elif self.expressao and self.expressao[-1] in operadores:
                self.expressao = self.expressao[:-1]  # troca o operador
        elif tecla == ",":
            ultimo_numero = self._ultimo_numero()
            if "," in ultimo_numero:
                return
            if not ultimo_numero:
                tecla = "0,"
        self.expressao += tecla

    def _ultimo_numero(self):
        numero = ""
        for c in reversed(self.expressao):
            if c.isdigit() or c == ",":
                numero = c + numero
            else:
                break
        return numero

    def _inverter_sinal(self):
        if not self.expressao:
            return
        try:
            self.expressao = formatar(-avaliar(self.expressao)).replace(".", ",")
        except Exception:
            pass

    def _porcentagem(self):
        if not self.expressao:
            return
        try:
            self.expressao = formatar(avaliar(self.expressao) / 100).replace(".", ",")
        except Exception:
            pass

    def _calcular(self):
        if not self.expressao:
            return
        try:
            resultado = formatar(avaliar(self.expressao)).replace(".", ",")
            self.historico.set(self.expressao + " =")
            self.expressao = resultado
            self.display.set(resultado)
        except ZeroDivisionError:
            self._erro("Divisão por zero")
        except Exception:
            self._erro("Erro")
        self.resultado_exibido = True

    def _erro(self, mensagem):
        self.historico.set(self.expressao)
        self.expressao = ""
        self.display.set(mensagem)


if __name__ == "__main__":
    Calculadora().mainloop()
