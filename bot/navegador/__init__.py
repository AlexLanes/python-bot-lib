"""Pacote para Navegadore Web utilizando o `selenium` como abstração
## Dependência `bot[navegador]` necessária para utilizar `bot.navegador`

<br>

## Navegador
`Navegador.Edge()`  
`Navegador.Chrome()`  
`Navegador.Explorer()`  
`Navegador.FromDriver(driver, ...)`  
`Navegador.FromChromiumBinary("caminho", ...)`

## Util
- `Teclas` chars especiais para se enviar nos métodos `ElementoWEB.digitar()` ou `WebElement.send_keys()`
- `ErroNavegador` Classe base para todas as exceções do `Selenium`
- `ElementoNaoEncontrado` Exceção quando um elemento não é encontrado pelo método `Navegador.encontrar_elemento(localizador)`
"""

from bot.navegador.setup import *