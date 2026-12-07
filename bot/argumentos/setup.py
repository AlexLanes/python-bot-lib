# std
import sys, itertools
# interno
from bot.tipagem import primitivo
from bot.util import transformar_tipo

# primeiro argumento é sempre o nome do arquivo iniciado
ARGUMENTOS = sys.argv.copy()[1:]

class Argumentos:

    __p: list[str]
    __n: dict[str, str]

    def __init__ (self) -> None:
        # posicionais
        self.__p = []
        while ARGUMENTOS and not ARGUMENTOS[0].startswith("--"):
            self.__p.append(ARGUMENTOS.pop(0))

        # nomeados
        self.__n = {}
        for atual, proximo in itertools.pairwise(itertools.chain(ARGUMENTOS, [""])):
            if not atual.startswith("--"): continue
            self.__n[atual.lstrip("-").lower()] = proximo if not proximo.startswith("--") else ""

    def __repr__ (self) -> str:
        return f"<bot.Argumentos Posicionais={len(self.__p)} Nomeados={len(self.__n)}>"

    # ----------- #
    # Posicionais #
    # ----------- #

    def __getitem__ (self, index: int) -> str:
        return self.__p[index]

    def __len__ (self) -> int:
        return len(self.__p)

    def posicionais (self) -> list[str]:
        """Obter os argumentos posicionais
        - `bot.args[0]` para obter via index
        - `len(bot.args)` para obter a quantidade dos posicionais"""
        return self.__p.copy()

    # -------- #
    # Nomeados #
    # -------- #

    def __getattr__ (self, nome: str) -> str:
        if (valor := self.__n.get(nome.strip().lower(), None)) is not None:
            return valor
        raise AttributeError(f"Argumento {nome!r} não encontrada nos argumentos de inicialização")

    def __contains__ (self, nome: str) -> bool:
        return self.__n.get(nome.strip().lower(), None) is not None

    def nomeados (self) -> dict[str, str]:
        return self.__n.copy()

    def nomeado_ou[T: primitivo] (self, nome: str, default: T = "") -> T:
        return (
            transformar_tipo(self.__n[nome], type(default))
            if nome in self
            else default
        )

args = Argumentos()
"""Classe para obter argumentos de inicialização do Python
- Argumentos posicionais devem vir antes dos nomeados
- Argumentos nomeados: `--nome valor`
- Cobrir argumentos com aspas, caso possua espaço

### Exemplo
> `python main.py arg1 "arg 2" --nome Alex --idade 29`
```python
#-- Posicionais --#
assert len(bot.args) == 2
assert (bot.args[0] == "arg1") and (bot.args[1] == "arg 2")
assert bot.args.posicionais() == ["arg1", "arg 2"]

#-- Nomeados --#
assert bot.args.nomeados() == {'nome': 'Alex', 'idade': '29'}
assert ("Nome" in bot.args) and ("xpto" not in bot.args)
assert (bot.args.nome == "Alex") and (bot.args.idade == "29")
assert bot.args.nomeado_ou("idade", 0) == 29
assert bot.args.nomeado_ou("xpto", "default") == "default"
```"""

__all__ = ["args"]