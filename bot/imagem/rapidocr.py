# std
import typing
from dataclasses import dataclass
# interno
from bot.estruturas import String
from bot.imagem import Imagem, Coordenada, capturar_tela

@dataclass(slots=True, repr=False, eq=False)
class Item:
    texto: str
    confianca: float
    coordenada: Coordenada

    def __repr__ (self) -> str:
        return f"({self.texto!r} {self.confianca:.1%})"

@dataclass(slots=True, repr=False, eq=False)
class LerCollection:
    itens: list[Item]

    def __repr__ (self) -> str:
        return f"<LerCollection com {len(self)} iten(s)>"

    def __iter__ (self) -> typing.Generator[Item, None, None]:
        yield from self.itens

    def __len__ (self) -> int:
        return len(self.itens)

    def __bool__ (self) -> bool:
        return bool(self.itens)

    def procurar (self, texto: str) -> Item | None:
        """Retorna a primeira ocorrência do texto"""
        texto = texto.lower()
        return next(
            (t for t in self.itens if t.texto.lower() == texto),
            None
        )

    def filtrar_confianca (self, minima: float = 0.5) -> "LerCollection":
        """Retorna textos com confiança `>= mínima`"""
        return LerCollection([
            texto
            for texto in self.itens
            if texto.confianca >= minima
        ])

    def join (self, separador = " ") -> str:
        """Concatenar os textos com o `separador`"""
        return separador.join(t.texto for t in self.itens)

    def join_linhas (self, separador = " ", margem_y: int = 5) -> list[str]:
        """Concatenar as linhas dos textos com o `separador`
        - `margem_y` para agrupar linhas com a margem de erro `Y`"""
        return [
            separador.join(t.texto for t in linhas)
            for linhas in self.agrupar_linhas(margem_y)
        ]

    def agrupar_linhas (self, margem_y: int = 5) -> list[list[Item]]:
        """Agrupar as extrações pelas coordenadas da linha e ordenados pelo X
        - `margem_y` para agrupar linhas com a margem de erro `Y`"""
        return Coordenada.agrupar_linhas(self.itens, margem_y=margem_y)

    def combinar (self, separador: str = " ") -> Item | None:
        """Combinar todos os `Item` em um único"""
        if not self.itens: return None
        if len(self) == 1: return self.itens[0]

        x1 = min(item.coordenada.x for item in self.itens)
        y1 = min(item.coordenada.y for item in self.itens)
        x2 = max(item.coordenada.x + item.coordenada.largura for item in self.itens)
        y2 = max(item.coordenada.y + item.coordenada.altura for item in self.itens)

        return Item(
            texto = separador.join(item.texto for item in self.itens),
            confianca = sum(item.confianca for item in self.itens) / len(self.itens),
            coordenada = Coordenada(x = x1,
                                    y = y1,
                                    largura = x2 - x1,
                                    altura = y2 - y1)
        )

    def print (self, agrupar=False) -> typing.Self:
        itens = self.agrupar_linhas() if agrupar else self.itens
        print(*itens, sep="\n")
        return self

@dataclass(slots=True, repr=False, eq=False)
class DetectarCollection:
    itens: list[Coordenada]

    def __repr__ (self) -> str:
        return f"<DetectarCollection com {len(self)} iten(s)>"

    def __iter__ (self) -> typing.Generator[Coordenada, None, None]:
        yield from self.itens

    def __len__ (self) -> int:
        return len(self.itens)

    def __bool__ (self) -> bool:
        return bool(self.itens)

    def agrupar_linhas (self, margem_y: int = 5) -> list[list[Coordenada]]:
        """Agrupar pelas coordenadas da linha e ordenados pelo X
        - `margem_y` para agrupar linhas com a margem de erro `Y`"""
        return Coordenada.agrupar_linhas(self.itens, margem_y=margem_y)

class RapidOCR:
    """Classe de abstração do pacote `RapidOCR` para ler/detectar textos em imagens
    - A inicialização e primeira leitura é mais rápida em comparação com o `EasyOCR`
    - Se sai melhor lendo imagens inteiras e não pedaços na imagem"""

    def __init__ (self, *, logger=True, **configuracoes) -> None:
        try: from rapidocr import RapidOCR as Engine
        except ImportError: raise ImportError(
            "Dependência opcional 'bot[rapidocr]' necessária. "
            "Instale como 'bot[rapidocr]' para utilizar 'bot.imagem.RapidOCR'"
        )
        if not logger:
            from rapidocr.utils.log import logger
            logger.disabled = True
        self.engine = Engine(params=configuracoes or None)

    def ler_imagem (self, imagem: Imagem, *,
                          return_word_box = False,
                          text_score: float = 0.4,
                          box_thresh: float | None = None,
                          unclip_ratio: float | None = None) -> LerCollection:
        """Extrair dados de `(texto, coordenada, confiança)` da `imagem`
        - `text_score` confiança mínima para retornar um texto
        - `return_word_box` retornar as coordenadas individuais de cada palavra
        - `box_thresh` confiança mínima para aceitar uma região como possível texto durante a etapa de detecção
        - `unclip_ratio` controla a expansão das caixas de texto detectadas"""
        from rapidocr.utils.output import RapidOCROutput
        r = typing.cast(
            RapidOCROutput,
            self.engine(imagem.pixels,
                        use_det=True, use_cls=True, use_rec=True,
                        text_score=text_score,
                        return_word_box=return_word_box,
                        box_thresh=box_thresh,
                        unclip_ratio=unclip_ratio)
        )
        if return_word_box:
            resultados: typing.Iterable[tuple[str, float, list[list[int]]]] = (
                (texto, confianca, bbox)
                for item in r.word_results
                for texto, confianca, bbox in item # type: ignore
            )
        else: resultados = zip(
            r.txts or (),
            r.scores or (),
            r.boxes if r.boxes is not None else ()
        )
        return LerCollection([
            Item(
                texto = texto.strip(),
                confianca = float(confianca),
                coordenada = Coordenada(
                    x = int(bbox[0][0]),
                    y = int(bbox[0][1]),
                    largura = int(bbox[2][0] - bbox[0][0]),
                    altura = int(bbox[2][1] - bbox[0][1])
                )
            )
            for texto, confianca, bbox in resultados
        ])

    def ler_tela (self, regiao: Coordenada | None = None,
                        cinza = False, *,
                        return_word_box = False,
                        text_score: float = 0.4,
                        box_thresh: float | None = None,
                        unclip_ratio: float | None = None) -> LerCollection:
        """Extrair dados de `(texto, coordenada, confiança)` da tela inteira ou `regiao`
        - `cinza` para capturar como cinza
        - `text_score` confiança mínima para retornar um texto
        - `return_word_box` retornar as coordenadas individuais de cada palavra
        - `box_thresh` confiança mínima para aceitar uma região como possível texto durante a etapa de detecção
        - `unclip_ratio` controla a expansão das caixas de texto detectadas"""
        imagem = capturar_tela(regiao, cinza)
        extracao = self.ler_imagem(imagem,
                                   return_word_box=return_word_box,
                                   text_score=text_score,
                                   box_thresh=box_thresh,
                                   unclip_ratio=unclip_ratio)

        # offset região da tela
        if regiao is not None:
            for item in extracao:
                item.coordenada.incrementar(x=regiao.x, y=regiao.y)

        return extracao

    def ler_tabela (self, referencia: Imagem | Coordenada,
                          nomes_colunas: typing.Sequence[str] | None = None,
                          *,
                          modo: typing.Literal["headers-left-align", "ponto-central"] = "headers-left-align",
                          margem_y_linhas: int = 5,
                          text_score: float = 0.4,
                          box_thresh: float | None = None,
                          unclip_ratio: float | None = None) -> list[dict[str, Item]]:
        """Extrair as colunas e linhas da `referencia (Imagem ou Coordenada da Tela)` sendo uma tabela
        - `modo="headers-left-align"`: tabelas com os nomes das colunas `left-align`
        - `modo="ponto-central"`: utiliza o ponto médio entre os centros dos headers para delimitar as colunas
        - `nomes_colunas` limitar, renomear e buscar pelas colunas desejadas
        - `margem_y_linhas` para agrupar linhas com a margem de erro `Y`
        - Retornado as linhas com as colunas que possuem texto `[{ nome_coluna1: Item, nome_coluna2: Item }, ...]`"""
        if isinstance(referencia, Imagem):
            largura_imagem, _ = referencia.dimensao
            linhas = self.ler_imagem(referencia, text_score=text_score, box_thresh=box_thresh, unclip_ratio=unclip_ratio)\
                         .agrupar_linhas(margem_y_linhas)
        else:
            largura_imagem = referencia.largura
            linhas = self.ler_tela(referencia, text_score=text_score, box_thresh=box_thresh, unclip_ratio=unclip_ratio)\
                         .agrupar_linhas(margem_y_linhas)

        tabela = list[dict[str, Item]]()
        if len(linhas) <= 1: return tabela
        linha_colunas, *linhas = linhas

        # Extrair os nomes no header
        nomes = {
            String(coluna).normalizar(): coluna
            for coluna in (nomes_colunas or [item.texto for item in linha_colunas])
        }
        headers = {
            nome: item.coordenada
            for item in linha_colunas
            if (nome := nomes.get(String(item.texto).normalizar()))
        }
        if len(headers) < len(nomes):
            raise ValueError(f"Falha ao ler tabela da imagem, alguma coluna não encontrada: {nomes_colunas} -> {list(headers.keys())}")

        match modo:
            case "headers-left-align":
                # Obter regiões dos headers completas para ir até antes do começo do próximo header
                regiao_headers = [item.coordenada for item in linha_colunas]
                for i, coordenada in enumerate(regiao_headers):
                    acrescimo_largura = regiao_headers[i + 1].x if i < len(regiao_headers) - 1 else largura_imagem
                    coordenada.largura += acrescimo_largura - coordenada.x - coordenada.largura - 2
                # Obter os textos dos headers de cada linha
                for itens in linhas:
                    linha = {
                        nome: item
                        for nome, header in headers.items()
                        if (item := LerCollection([
                            i for i in itens
                            if header.x <= i.coordenada.centro()[0] <= (header.x + header.largura)
                        ]).combinar())
                    }
                    if linha: tabela.append(linha)

            case "ponto-central":
                # Calcular os limites dos headers pelo centro
                centro_headers = sorted((header.x + header.largura / 2, nome)
                                        for nome, header in headers.items())
                limites = [0]
                for (x1, _), (x2, _) in zip(centro_headers, centro_headers[1:]):
                    limites.append(round((x1 + x2) / 2))
                limites.append(largura_imagem)
                # Obter os textos dos headers de cada linha
                for itens in linhas:
                    linha = {}
                    for i, (_, nome) in enumerate(centro_headers):
                        inicio, fim = limites[i], limites[i + 1]
                        item = LerCollection([
                            item for item in itens
                            if inicio <= item.coordenada.centro()[0] < fim
                        ]).combinar()
                        if item: linha[nome] = item
                    if linha: tabela.append(linha)

            case _:
                raise ValueError(f"Modo para calcular a leitura de tabela inesperado '{modo}'")

        return tabela

    def detectar_imagem (self, imagem: Imagem, *,
                               box_thresh: float | None = None,
                               unclip_ratio: float | None = None) -> DetectarCollection:
        """Detectar coordenadas de texto na `imagem`
        - `box_thresh` confiança mínima para aceitar uma região como possível texto durante a etapa de detecção
        - `unclip_ratio` controla a expansão das caixas de texto detectadas"""
        from rapidocr.ch_ppocr_det.utils import TextDetOutput
        resultado = typing.cast(
            TextDetOutput,
            self.engine(
                imagem.pixels,
                use_det=True, use_cls=False, use_rec=False,
                box_thresh=box_thresh,
                unclip_ratio=unclip_ratio
            )
        )
        return DetectarCollection([
            Coordenada.FromBox((
                max(0, min(p[0] for p in bbox)),
                max(0, min(p[1] for p in bbox)),
                max(p[0] for p in bbox),
                max(p[1] for p in bbox)
            ))
            for bbox in (resultado.boxes if resultado.boxes is not None else [])
        ])

    def detectar_tela (self, regiao: Coordenada | None = None,
                             cinza = False, *,
                             box_thresh: float | None = None,
                             unclip_ratio: float | None = None) -> DetectarCollection:
        """Detectar coordenadas de texto na tela inteira ou `regiao`
        - `cinza` para capturar como cinza
        - `box_thresh` confiança mínima para aceitar uma região como possível texto durante a etapa de detecção
        - `unclip_ratio` controla a expansão das caixas de texto detectadas"""
        imagem = capturar_tela(regiao, cinza)
        coordenadas = self.detectar_imagem(imagem, box_thresh=box_thresh, unclip_ratio=unclip_ratio)

        # Corrigir offset com a região informada
        if regiao:
            for coordenada in coordenadas:
                coordenada.incrementar(x=regiao.x, y=regiao.y)

        return coordenadas

    def exibir_textos (self, referencia: Imagem | Coordenada) -> None:
        """Extrair o texto da `referencia (Imagem ou Coordenada da Tela)` e exibir em uma janela"""
        imagem = referencia if isinstance(referencia, Imagem) else capturar_tela(referencia)
        collection = self.ler_imagem(imagem).print()
        imagem.exibir([
            (item.coordenada, item.texto)
            for item in collection
        ])

__all__ = ["RapidOCR"]