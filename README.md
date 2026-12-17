## Biblioteca com funcionalidades gerais para criação de automações para o Windows

⚠️ <span style="color: red;"><strong>Python</strong> <code>&gt;=3.12</code></span> ⚠️

> **Instalação via url do release no github:**  
Via pip `pip install https://github.com/AlexLanes/python-bot-lib/releases/download/v8.2/bot-8.2-py3-none-any.whl`  
Via uv `uv add https://github.com/AlexLanes/python-bot-lib/releases/download/v8.2/bot-8.2-py3-none-any.whl`

> **Para referenciar como dependência:**  
Utilizar o link para o arquivo **whl** do release `bot @ https://github.com/AlexLanes/python-bot-lib/releases/download/v8.2/bot-8.2-py3-none-any.whl`  
Utilizar o caminho para o arquivo **whl** baixado `bot @ file://.../bot-8.2-py3-none-any.whl`

> Os pacotes podem ser encontrados diretamentes no namespace **bot** após import da biblioteca **import bot** ou importado diretamente o pacote desejado **from bot import pacote**


## Changelog 🔧

<details>
<summary>v8.2</summary>

- `Coordenada` adicionado novos métodos
- Pacote `navegador` refatorado implementações dos navegadors e adicionado como `@classmethod` e `Navegador`
- Pacote `imagem` renomeado dependencia `ocr` para `easyocr`
- Pacote `imagem` criado dependencia `rapidocr`
- Pacote `imagem` adicionado propriedades na `Imagem` e suporte a contorno no método `exibir()` 
- Pacote `tempo` adicionado método `Cronometro.Medir()` para medir execução de um bloco

</details>
<details>
<summary>v8.1</summary>

- Pacote `argumentos`: Renomeado para variável `bot.args` e alterado forma de se acessar os argumentos igual ao `bot.config`
- Pacote `configfile`: Adicionado módulo `load_dotenv` para carregar arquivos `.env`
- Pacote `http`: Removido métodos do `Response` iguais ao original e `Url` incrementado

</details>
<details>
<summary>v8.0</summary>

- Criado `http.download`
- Criado métodos `Caminho.descompactar()` e `Caminho.DiretorioTemporario()`
- Alterado métodos do `Caminho` renomear e mover para retornarem o caminho gerado
- Adicionado e alterado métodos de pesquisa de elementos e navegação no `navegador`
- Separado métodos de `click` e `scroll` do pacote `mouse` para métodos individuais
- Combinado `aguardar` e `esperar` do pacote `tempo`
- Adicionado método para `.colar()` no retorno do `sistema.copiar_texto()`
- Alterado forma de se baixar ffmpeg para o `video.GravadorTela()`
- Incluído script para inicializar o `inspect` pelo pacote `sistema`
- Refatorado `estruturas.Resultado` para `erro.Result`
- Removido namespace dos pacotes `util` e `tipagem`. Necessário importar diretamente

</details>
<details>
<summary>v7.4</summary>

- Alterado `JanelaW32` para os métodos dialogo() e popup() usarem um sistema de registro dos classnames
- Alterado `mouse.mover_deslizando()` para calcular os pontos com base no **Bresenham**
- Adicionado método `Coordenada.random()`

</details>
<details>
<summary>v7.3</summary>

- Diminuido delays do `Mouse` e `Teclado`
- Alterado `Teclado.apertar` para `teclar`
- Alterado `ElementoW32.scroll` para `scroll_mouse`
- Criado controle `ElementoW32.scroll` para scroll via elemento
- Alterado métodos da `JanelaW32` `dialogo popup tooltips`
- Criado `JanelaW32.aguardar_fechar`
- Adicionado método `.critico` no logger e tracer

</details>
<details>
<summary>v7.2</summary>

- Alterações `ElementoW32` para separar métodos virtuais do `mouse/teclado`
- Alterações `ElementoUIA` para agrupar os Patterns e Tipos dos controles em classe própria
- Adicionado `@overload` no filtro da `JanelaW32` para buscar via nome
- Alterado `JanelaW32.janela_processo()` pelo operador `@` na `JanelaW32` e `ElementoW32` para buscar via nome
- Renomeado `JanelaUIA.menu()` para `.abrir_menu()` e adicionado versão no `JanelaW32`
- Refatorado `JanelaUIA.selecionar()` para controle no `ElementoW32.combobox()`

</details>
<details>
<summary>v7.1</summary>

- Removido acessor de elemento `__getattr__` e alterado `__getitem__` na `JanelaW32` e `ElementoW32`
- Incluído novos acessores de elementos `/ // > >> <<` na `JanelaW32` e `ElementoW32`
- Adicionado método no `abrir_abas()` e removido propriedades do `ElementoUIA`

</details>
<details>
<summary>v7.0</summary>

- Alterado formato para `PascalCase` de diversos métodos que são `@classmethod`
- Alterado pacote `email` para se obter e modificar emails
- Alterado pacote `sistema` na manipulação da `Resolucao` e `AbrirProcesso`
- Alterado pacote `configfile` e renomeado variável de acesso para `bot.config`
- Alterado `formatos.Unmarshaller` para usar dependência `msgspec`
- Alterado `formatos.Json` pelas funções `stringify` `validar` `decode`
- Alterado pacote `database` para ser opcional e usar dependência `sqlize`

</details>
<details>
<summary>v6.0</summary>

- Alterado `formatos.Unmarshaller` para user dependência `msgspec`
- Alterado comportamento do `ResultadoSQL`
- Alterado pacotes `imagem` `navegador` `dataset` para serem opcionais devido ao tamanho das dependências
- Alterado métodos do `Navegador` e adicionado outros
- Alterado handlers do `logger` para diminuir o tamanho do `stdout`

</details>


## Descrição breve dos pacotes com algumas funcionalidades
Veja a descrição dos pacotes para mais detalhes e inspecionar as funções e classes disponíveis para um melhor contexto

### `argumentos`
Pacote para obter argumentos de inicialização do Python
- Argumentos posicionais devem vir antes dos nomeados
- Argumentos nomeados: `--nome valor`
- Cobrir argumentos com aspas, caso possua espaço
#### Exemplo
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
```

### `configfile`
Pacote para inicialização de variáveis a partir de arquivo de configuração **.ini**
- Para concatenação de valores, utilizar a sintaxe `${opção}` `${seção:opção}`
- `#` ou `;` comenta a linha se tiver no começo
- Arquivos terminados em `.ini` devem estar presente em `DIRETORIO_EXECUCAO`

#### Exemplo
```
[LOGIN]
usuario = rpa
senha = 123

[email]
usuario = ${LOGIN:usuario}@gmail.com
ativado = True
```

#### Utilização
```python
import bot

#-- Consultar as Seções --#
print("Secões", bot.config.secoes())
#-- Consultar existência de Seção --#
print("login" in bot.config)
#-- Obter Seção --#
print(login := bot.config.login)
#-- Opções da Seção --#
print("Opções Seção", login.opcoes())
#-- Consultar existência de Opção na Seção --#
print("usuario" in login)
#-- Consultar valor de Opção na Seção --#
print(login.usuario)
print(login.obter_ou("usuario", default=""))
a, b, c = login.obter("a", "b", "c")
```

#### Utilizando `dotenv`  
> Módulo responsável por ler e carregar os arquivos `.env` nas variáveis de ambiente. Carregamento automático  
> `from bot.configfile import load_dotenv as _`

### `dataset`
Pacote para ler e escrever dados estruturados como `xlsx` e `csv`  
> Exportado `DataFrame` do pacote `polars`
### Dependência `bot[dataset]` necessária para utilizar `bot.dataset`

```python
# Excel
excel = bot.dataset.Excel("./exemplo.xlsx")
# Ler a `planilha` do excel 
dados = excel.ler_planilha("nome planilha")
# Criar um arquivo excel no `caminho` com os dados informados de `planilhas`
caminho = excel.escrever(
    planilha1 = [{"nome": "a", "valor": 1}, {"nome": "b", "valor": 2}],
    planilha2 = [{"codigo": "a", "descricao": ""}, {"codigo": "b", "descricao": ""}],
)

# Csv
csv = bot.dataset.Csv("./exemplo.csv")
# Ler o csv
dados = csv.ler()
# Criar um arquivo csv no `caminho` com os `dados` informados
caminho = csv.escrever([
    {"nome": "a", "valor": 1},
    {"nome": "b", "valor": 2}
])
```

### `email`
Pacote agregrador de funções para envio e leitura de e-mail
```python
# Enviar email para uma lista de `destinatarios` com `assunto`, `conteudo` e lista de `anexos`
# Utiliza variáveis do `configfile` para conexão
# Retornado um `Result` para não propagar `Exception`
enviar_email (
    destinatarios: Iterable[email],
    assunto = "",
    conteudo = "",
    anexos: list[Caminho] = [],
    no_reply: bool = True
) -> Result[None]

# Criar uma conexão IMAP para realizar a leitura / modificações em Emails
with CaixaEntradaIMAP(usuario="", senha="") as caixa:
    for email in caixa.obter(1, mais_recentes=True):
        print(email)
```

### `erro`
Pacote agregador de itens para tratativas de `Exceptions`
```python
# Realizar `tentativas` de se chamar uma função e, em caso de erro, aguardar `segundos` e tentar novamente
@retry (
    *erro: type[Exception],
    tentativas = 3,
    segundos = 5,
    ignorar: tuple[type[Exception], ...] = (NotImplementedError,),
    on_error: lambda args, kwargs: ..., = None
)

# Classe para capturar o `return | Exception` de chamadas de uma função
# Alternativa para não propagar o erro e nem precisar utilizar `try-except`
Result[T](funcao: (...) -> T, *args, **kwargs)
@Result.decorador

# Adicionar uma mensagem de prefixo no erro, caso a função resulte em `Exception`
@adicionar_prefixo (prefixo="Erro ao realizar XPTO")
@adicionar_prefixo (lambda args, kwargs: f"Erro ao realizar XPTO com os argumentos: {args}")
```

### `estruturas`
Pacote agregador com estruturas de dados
```python
# Extensão da classe nativa `str` com utilitários adicionais,
# principalmente para operações com expressões regulares e
# normalização de texto
String("xpto").normalizar()
String("xpto").re_search(r"\w+")

# Classe para realizar comparações e operações matemáticas com precisão em números com ponto flutuante
Decimal(valor: str, precisao: int, separador_decimal: str)

# Classe para representar uma parte de uma região na tela
Coordenada(x: int, y: int, largura: int, altura: int)

# Dicionário que armazena e acessa chaves sempre na forma `String(chave).normalizar()`
DictNormalizado[T](d: Mapping[str, T] | None = None)
```

### `formatos`
Pacote agregador para diferentes tipos de formatos de dados
```python
# Validar se o `item` possui o `formato`
def validar[T] (item: object, formato: type[T]) -> bool: ...

# Formatar o `item` para `JSON String`
def stringify (item: object, *, indentar: bool = False) -> str: ...

# Realizar o decode do `item`, em seu formato `str` `bytes`, usando o `decoder` informado
def decode[T] (item: str | bytes, *,
               decoder: Literal["json", "toml", "yaml"] = "json",
               formato: type[T] | Any = Any) -> T:

# Classe Base usada para transformação de um `dict` para uma Classe Modelo
class Dados (Unmarshaller):
    id: int
    nome: str
dados: Dados = Dados.Unmarshal({"id": 1, "nome": "Alex"})

# Classe de manipulação do XML
ElementoXML.Parse(xml: str | Caminho) -> ElementoXML
ElementoXML(
    nome: str,
    texto: str | None = None,
    namespace: tipagem.url | None = None,
    atributos: dict[str, str] | None = None
)
```

### `ftp`
Pacote destinado ao protocolo FTP
```python
# Classe de abstração do `ftplib`
# Utiliza variáveis do `configfile` para conexão
FTP()
```

### `http`
Pacote destinado ao protocolo http
```python
# Enviar um request conforme parâmetros
# Retorna um `ResponseHttp` com métodos adicionais ao `httpx.Response`
request(
    metodo: Literal['HEAD', 'OPTIONS', 'GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    url: str,
    query: QueryParamTypes | None = None,
    headers: HeaderTypes | None = None,
    *,
    json: object | None = None,
    conteudo: RequestContent | None = None,
    dados: RequestData | None = None,
    arquivos: RequestFiles | None = None,
    follow_redirects: bool = False,
    timeout: TimeoutTypes = 60,
    verify: str | bool = True
) -> ResponseHttp

# Criar um cliente `HTTP` para realizar requests
# Extensão do `httpx.Client`
# Retorno dos métodos `request, get, post, put, ...` é um `ResponseHttp` com métodos adicionais ao `httpx.Response`
ClienteHttp(
    base_url: URLTypes,
    headers: HeaderTypes | None = None,
    verify: str | bool = True,
    timeout: TimeoutTypes = DEFAULT_TIMEOUT_CONFIG,
    ...
)

# Classe manipulação e parse de um URL
Url(...)
Url.Parse(url: str)
```

### `imagem`
Pacote agregador para ações envolvendo imagens
### Dependência `bot[imagem]` necessária para utilizar `Imagem`

```python
# Classe para manipulação e procura de imagem
Imagem(caminho: Caminho | str)
Imagem.FromBase64(str)
Imagem.FromBytes(bytes)

# Capturar imagem da tela na `regiao` informada e transformar para `cinza` se requisitado
capturar_tela(
    regiao: Coordenada | None = None,
    cinza = False
) -> Imagem
```

### Dependência `bot[rapidocr]` necessária para utilizar `RapidOCR` e `Imagem`
```python
# Classe de abstração do pacote `RapidOCR` para ler/detectar textos em imagens
RapidOCR()
    # Extrair dados de `(texto, coordenada, confiança)` da `imagem`
    .ler_imagem (imagem: Imagem) -> LerCollection
    # Detectar coordenadas de texto na `imagem`
    .detectar_imagem (imagem: Imagem) -> DetectarCollection
    ...
```

### Dependência `bot[easyocr]` necessária para utilizar `EasyOCR` e `Imagem`
```python
# Classe de abstração do pacote `EasyOCR` para ler/detectar textos em imagens
EasyOCR()
    # Extrair informações da tela
    .ler_tela (regiao: Coordenada | None = None) -> list[tuple[str, Coordenada, float]]
    # Extrair coordenadas de textos da tela
    .detectar_tela (regiao: Coordenada | None = None) -> list[Coordenada]
    ...
```

### `logger`
Pacote para realizar e tratar Logs
```python
# Log para diferentes níveis com o nome `BOT`
logger.debug (mensagem: str) -> MainLogger
logger.informar (mensagem: str) -> MainLogger
logger.alertar (mensagem: str) -> MainLogger
logger.erro (mensagem: str, excecao: Exception | None = None) -> MainLogger
# Possível de se passar itens extra com os argumentos nomeados
# Aparecerão na propriedade `extra`
logger.informar (
    mensagem: str,
    # Exemplo
    quantidade = 10,
    itens = [...],
    dados = {...}
) -> MainLogger

# Criar um logger com nome próprio
# Útil para identificar uma execução
from bot.logger.interfaces import MainLogger
logger = MainLogger("MEU_LOG")             # 1
logger = bot.logger.ObterLogger("MEU_LOG") # 2

# Necessário inicializar manualmente em algum logger para configurar os handlers e formato
logger.inicializar()

# Obter o `TracerLogger` utilizado para realizar o rastreamento de um processo
# Possível de se realizar os logs com a mesma interface que o `MainLogger`
from bot.logger.interfaces import TracerLogger
tracer: TracerLogger = logger.obter_tracer(chave="")
# Sinalizar o encerramento do tracer
tracer.encerrar("SUCCESS", "Sucesso ao se realizar determinada Ação")
tracer.encerrar("ERROR", "Falha ao realizar determinada Ação")
# Pode ser usado com o with para encerramento automático
with logger.obter_tracer(chave="") as tracer: ...

# Loggar o tempo de execução de uma função
@logger.tempo_execucao
```

### `mouse`
Pacote para realizar ações com o mouse
```python
#-- Obter a posição `(x, y)` atual do mouse --#
posicao_atual() -> tuple[int, int]

#-- Movimentar o Mouse --#
mover (coordenada: tuple[int, int] | Coordenada) -> Mouse
mover_relativo (x: int = 0, y: int = 0) -> Mouse
mover_deslizando (self, coordenada: tuple[int, int] | Coordenada)

#-- Realizar clicks --#
clicar () -> Mouse
clicar_duplo () -> Mouse
clicar_meio () -> Mouse
clicar_direito () -> Mouse

#-- Realizar o scroll vertical `quantidade` vezes --#
scroll (quantidade: int = 1) -> Mouse
scroll_up (quantidade: int = 1) -> Mouse
```

Possível de ser executado como módulo para fazer 
um loop de `print()` com a posição e cor da posição atual do mouse
- python -m `bot.mouse`
- uv run -m `bot.mouse`

### `navegador`
Pacote para Navegadore Web utilizando o `selenium` como abstração
> Navegadores são abertos em sua inicialização e fechados quando a sua referencia sair do escopo ou caso seja feito `del navegador`.  
> Possível de se utilizar com o `with` para encerrar automaticamente

### Dependência `bot[navegador]` necessária para utilizar `bot.navegador`

```python
# Navegador Edge
with Navegador.Edge(...) as navegador: ...
navegador = Navegador.Edge(
    timeout = 30.0,
    download: str | Caminho = "./downloads",
    options_callback: Callable[[EdgeOptions], None] | None = None
)

# Navegador Chrome
with Navegador.Chrome(...) as navegador: ...
navegador = Navegador.Chrome(
    timeout = 30.0,
    download: str | Caminho = "./downloads",
    options_callback: Callable[[ChromeOptions], None] | None = None
)

# Navegador custom
Navegador.FromDriver(driver: ChromiumDriver, ...)
Navegador.FromChromiumBinary("caminho", ...)

# Alguns exemplos de métodos e propriedades:
titulo -> str
url -> tipagem.url
titulos() -> list[str]
pesquisar(url: str) -> Self
nova_aba () -> Self
fechar_aba () -> Self
encontrar (localizador: str | enum.Enum) -> ElementoWEB:
procurar (localizador: str | enum.Enum) -> list[ElementoWEB]:
```

### `sistema`
Pacote para realizar ações no sistema operacional
```python
# Classe para representação de caminhos, em sua versão absoluta, do sistema operacional e manipulação de arquivos/diretórios
Caminho("C:/caminho/completo")
Caminho(".", "pasta", "arquivo.txt")
Caminho() / "diretorio" / "arquivo.txt"
Caminho.DiretorioExecucao() / "arquivo.txt"

# Classe para manipulação de janelas e elementos para o backend Win32 e UIA
# docstring das classes com mais informações sobre a utilização
JanelaW32.FromFoco()                                        # Janela focada
JanelaW32("Título ou ClassName")                            # Procurar Janela visível
JanelaW32(lambda j: "titulo" in j.titulo and j.visivel)     # Procurar a janela com filtro dinâmico
JanelaW32(lambda j: ..., aguardar=10)                       # Aguardar por 10 segundos até encontrar a janela
JanelaW32.Iniciar("notepad", shell=True, aguardar=30)       # Iniciar uma janela via novo processo
# Combinar com script `uv run inspect` para visualizar a árvore de elementos

# Executar um comando com os `argumentos` no `prompt` e aguardar finalizar
executar(
    *argumentos: str,
    powershell: bool = False,
    timeout: float | None = None
) -> tuple[bool, str]

# Obter informações e realizar modificações da resolução da tela
r = Resolucao()
r == "1920x1080"
r.alterar(1920, 1080)

# Encerrar os processos do usuário atual que comecem com algum nome em `nome_processo`
encerrar_processos_usuario (*nome_processo: str) -> int
```

### `teclado`
Pacote para realizar ações com o teclado
```python
# Apertar e soltar as `teclas` uma vez
teclar (*teclas: tipagem.BOTOES_TECLADO | tipagem.char) -> Teclado

# Digitar os caracteres no `texto`
digitar (texto: str) -> Teclado

# Pressionar as `teclas` sequencialmente e soltá-las em ordem reversa
atalho (*teclas: tipagem.BOTOES_TECLADO | tipagem.char) -> Teclado
```

### `tempo`
Pacote destinado para ações que envolvam tempo e condições de espera
```python
# Sleep tradicional com padrão de 1 segundo
sleep(segundos=1)

# Obter `Datetime` conforme `Timezone` desejado
datetime_brt()
datetime_utc()

# Repetir a função `condição`, aguardando por `timeout` segundos, até que resulte em `True`
# Retorna uma classe especializada para se checar sucesso e obter o valor retornado
sucesso = aguardar(
    condicao: lambda: bool(),
    timeout:  int,
    delay =   0.01
)

# Classe para cronometrar o tempo decorrido
cronometro = Cronometro(precisao=3)
while cronometro < 10: ...

# Classe para se observar o tempo de execução e lançar `TimeoutError`
timeout = Timeout("Ação XPTO demorou de mais").horas(1).minutos(30)
while timeout.pendente(): ...
```

### `tipagem`
Pacote para armazenar tipos utilizados pelos demais pacotes

### `util`
Pacote agregador de funções utilitárias

### `video`
Pacote agregador para ações envolvendo vídeos
```python
# Classe para realizar a captura de vídeo da tela utilizando o `ffmpeg`
gravador = GravadorTela().registrar_limpeza_diretorio().iniciar()
...
caminho = gravador.parar()
# a gravação ficará aberta até o fim do Python caso não encerrada manualmente
```