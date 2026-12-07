"""Biblioteca com funcionalidades gerais para criação de automações para o Windows"""

# Não pode ser usado internamente importando relativamente
from bot.configfile.setup import config
from bot.argumentos.setup import args
from bot.logger.setup     import logger
from bot.mouse.setup      import mouse
from bot.teclado.setup    import teclado

from bot import (
    sistema,
    estruturas,

    email,
    erro,
    formatos,
    ftp,
    http,
    tempo,
    video
)