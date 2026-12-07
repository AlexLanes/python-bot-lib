"""Módulo responsável por ler e carregar os arquivos `.env` nas variáveis de ambiente
- Utilizado com `os.getenv()`
- Carregamento automático no import `from bot.configfile import load_dotenv as _`
- Arquivos `.env` devem estar no diretório de execução"""

# std
import os, re
# interno
from bot.sistema import Caminho

RE_VAR_PATTERN = re.compile(r"\$\{([A-Za-z_][\w]*)\}")
"""${VAR_NAME}"""

def interpolar (valor: str, variaveis: dict[str, str], visitado: set[str] | None = None) -> str:
    def substituir (match: re.Match) -> str:
        chave: str = match.group(1)
        if visitado is not None and chave in visitado:
            raise ValueError(f"Dependência circular ao inicializar o `.env`: {chave}")
        if chave not in variaveis:
            return match.group(0)
        visitando = { chave }
        return interpolar(valor = variaveis[chave],
                          variaveis = variaveis,
                          visitado = visitando if visitado is None else visitado | visitando)

    return RE_VAR_PATTERN.sub(substituir, valor)

def parser_chave_valor (linha: str) -> dict[str, str]:
    # Vazia ou Comentário
    if not linha or linha.startswith("#"): return {}
    # Sem Valor
    if "=" not in linha: return { linha: "" }

    chave, valor = map(str.strip, linha.split("=", 1))
    possui_char_comentario = "#" in valor
    inicia_como_string = valor.startswith(("'", '"'))

    # Remove comentários ao final da linha
    # Entre aspas é preservado "" ''
    if possui_char_comentario and not inicia_como_string:
        valor = valor.split("#")[0].rstrip()
    elif possui_char_comentario and inicia_como_string:
        char_aspa = valor[0]
        fim_aspas = valor.find(char_aspa, 1)
        if fim_aspas != -1:
            valor = valor[0 : fim_aspas + 1]

    # Remove aspas de string do começo e fim
    if inicia_como_string and (aspas := valor[0]) == valor[-1]:
        valor = valor.strip(aspas)

    return { chave: valor }

def load_env (arquivo: Caminho) -> None:
    variaveis = dict[str, str]()

    for linha in map(str.strip, arquivo.ler_texto().splitlines()):
        chave_valor = parser_chave_valor(linha)
        variaveis |= chave_valor

    for chave, valor in variaveis.items():
        valor = interpolar(valor, variaveis) if len(valor) > 3 else valor
        os.environ[chave] = valor

for arquivo in Caminho.DiretorioExecucao().procurar(lambda c: c.prefixo.endswith(".env")):
    load_env(arquivo)
