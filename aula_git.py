"""Slides da parte teórica da aula de Git (manim-slides).

Renderizar:   manim-slides render --quality=m aula_git.py AulaGit  (960x720; use --quality=, -qh vira -h)
Apresentar:   manim-slides present AulaGit
Plano B HTML: manim-slides convert AulaGit aula_git.html --open

Textos: todos em textos.json (um bloco por slide). Edite lá, não aqui.
Só usa Text (Pango): não precisa de LaTeX.
"""

import json
from pathlib import Path


from manim import (
    BOLD,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    Arrow,
    Circumscribe,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    GrowFromCenter,
    ImageMobject,
    Indicate,
    Line,
    MoveAlongPath,
    Rectangle,
    RoundedRectangle,
    Text,
    Transform,
    TransformFromCopy,
    VGroup,
    VMobject,
    RESAMPLING_ALGORITHMS,
    Write,
    config,
)
from manim_slides import Slide

# ---------------------------------------------------------------- estilo
config.background_color = "#FFFFFF"
# Tela 4:3 (o apresentador usa essa proporção). Altura do quadro fica em 8 unidades,
# então os tamanhos de fonte valem o mesmo que no 16:9; só a largura encolhe.
# Mantém a altura escolhida pela qualidade (-ql = 480, --quality=h = 1080) e ajusta a largura.
config.pixel_width = round(config.pixel_height * 4 / 3)
config.frame_height = 8.0
config.frame_width = 8.0 * 4 / 3
W = config.frame_width  # ~10.67

FG = "#1E1E1E"
MUTED = "#6B6B6B"
GIT = "#F05032"  # laranja do logo do git
BLUE = "#2F6FD1"
GREEN = "#2E9E5B"
PURPLE = "#7B4FC9"
ORANGE = "#F28C28"
RED = "#D64545"
LOCAL_BG = "#E9F7EF"
REMOTE_BG = "#F1EBFB"

FONT = "Segoe UI"
MONO = "Consolas"


def T(s, size=32, color=FG, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def TC(s, size=32, color=FG, buff=0.1, **kw):
    """Texto de várias linhas, centralizado (Text alinha à esquerda)."""
    return VGroup(*[T(line, size, color, **kw) for line in s.split("\n")]).arrange(DOWN, buff=buff)


def code(s, size=28, color=FG, **kw):
    return Text(s, font=MONO, font_size=size, color=color, **kw)


def fit(m, maxw=None):
    """Encolhe m se passar da largura útil da tela."""
    maxw = maxw or W - 0.9
    if m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def title(s):
    return fit(T(s, 44, weight=BOLD)).to_edge(UP, buff=0.35)


def bullets(items, size=30, buff=0.35):
    rows = VGroup(*[T(f"•  {i}", size) for i in items])
    return rows.arrange(DOWN, aligned_edge=LEFT, buff=buff)


def card(w, h, color, opacity=0.12, radius=0.15):
    return RoundedRectangle(
        corner_radius=radius,
        width=w,
        height=h,
        stroke_color=color,
        stroke_width=3,
        fill_color=color,
        fill_opacity=opacity,
    )


def file_icon(color=BLUE, w=0.42, h=0.55):
    return card(w, h, color, opacity=0.25, radius=0.06)


def tag(s, color):
    t = code(s, 22, color="#FFFFFF", weight=BOLD)
    box = card(t.width + 0.35, 0.45, color, opacity=1, radius=0.1)
    return VGroup(box, t.move_to(box))


# ---------------------------------------------------------------- textos
# Todos os textos vêm de textos.json (mesma pasta). Edite lá, não aqui.
TEXTOS_JSON = Path(__file__).with_name("textos.json")
with TEXTOS_JSON.open(encoding="utf-8") as _f:
    TXT = json.load(_f)


def tamanho(lista, n, onde):
    """Listas cuja posição de cada item está fixa no layout."""
    if len(lista) != n:
        raise ValueError(f"textos.json: {onde} precisa ter {n} itens (tem {len(lista)}).")
    return lista


# ---------------------------------------------------------------- slides
class AulaGit(Slide):
    def construct(self):
        self.capa()
        self.mapa()
        self.abertura()
        self.historia()
        self.snapshots()
        self.diff()
        self.git_vs_github()
        self.ciencia_de_dados()
        self.quatro_areas()
        self.branches()
        self.github_flow()
        self.repositorio()

    # util
    def next_slide(self, *args, **kwargs):
        # Segura um instante o estado final: sem isso o último quadro do slide
        # (o que fica parado na tela) sai com a última letra ainda aparecendo.
        # Sem animação ainda (ex.: início da cena), não espera: evitaria um slide vazio.
        if self._current_animation > self._start_animation:
            self.wait(0.15)
        super().next_slide(*args, **kwargs)

    def limpar(self, notes=""):
        # notes vale para o slide que COMEÇA aqui (a limpeza + o conteúdo novo),
        # não para o que está terminando. Regra do next_slide do manim-slides.
        self.next_slide(notes=notes)
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

    # 1 -----------------------------------------------------------------
    def capa(self):
        tx = TXT["capa"]
        self.next_slide(notes=tx["notas"])
        # mini grafo de commits como "logo"
        a, b, c = Dot([-1, 0, 0], 0.16, color=GIT), Dot([0, 0, 0], 0.16, color=GIT), Dot([1, 0.7, 0], 0.16, color=GIT)
        d = Dot([2, 0, 0], 0.16, color=GIT)
        linhas = VGroup(
            Line(a, b, color=GIT, stroke_width=6),
            Line(b, c, color=GIT, stroke_width=6),
            Line(b, d, color=GIT, stroke_width=6),
            Line(c, d, color=GIT, stroke_width=6),
        )
        logo = VGroup(linhas, a, b, c, d).move_to(UP * 1.6)
        t = fit(T(tx["titulo"], 56, weight=BOLD)).next_to(logo, DOWN, buff=0.6)
        sub = fit(TC(tx["subtitulo"], 32, MUTED)).next_to(t, DOWN, buff=0.3)

        self.play(Create(linhas), *[GrowFromCenter(x) for x in (a, b, c, d)], run_time=1.5)
        self.play(Write(t), FadeIn(sub, shift=UP * 0.2))

    def mapa(self):
        tx = TXT["mapa"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        lista = bullets(tx["itens"])
        fit(lista).next_to(tt, DOWN, buff=0.6)
        self.play(FadeIn(tt))
        self.play(FadeIn(lista, lag_ratio=0.15, shift=RIGHT * 0.2), run_time=2)

    # 2 -----------------------------------------------------------------
    def abertura(self):
        tx = TXT["abertura"]
        self.limpar(notes=tx["notas"])

        linhas = VGroup()
        for n in tx["arquivos"]:
            icon = file_icon(ORANGE)
            linhas.add(VGroup(icon, code(n, 26).next_to(icon, RIGHT, buff=0.3)))
        fit(linhas.arrange(DOWN, aligned_edge=LEFT, buff=0.3)).move_to(UP * 0.8)

        for ln in linhas:
            self.play(FadeIn(ln, shift=DOWN * 0.2), run_time=0.45)

        self.next_slide(notes=tx["notas_perguntas"])

        perguntas = VGroup(*[T(p, 30, RED) for p in tx["perguntas"]])
        fit(perguntas.arrange(DOWN, buff=0.2)).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(perguntas, lag_ratio=0.3), run_time=1.5)

        self.next_slide(notes=tx["notas_resposta"])
        resp = fit(TC(tx["resposta"], 52, GIT, weight=BOLD))
        self.play(FadeOut(linhas), FadeOut(perguntas))
        self.play(Write(resp))

    # 3 -----------------------------------------------------------------
    def historia(self):
        tx = TXT["historia"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        eixo = Line(LEFT * (W / 2 - 0.5), RIGHT * (W / 2 - 0.5), color=MUTED, stroke_width=4).shift(DOWN * 0.2)
        xs = [-3.9, -1.3, 1.3, 3.9]
        marcos = tamanho(tx["marcos"], len(xs), "historia.marcos")
        self.play(FadeIn(tt), Create(eixo))
        for x, marco in zip(xs, marcos):
            p = Dot([x, -0.2, 0], 0.13, color=GIT)
            a = T(marco["ano"], 34, GIT, weight=BOLD).next_to(p, UP, buff=0.3)
            d = fit(TC(marco["texto"], 22, buff=0.06), 2.5).next_to(p, DOWN, buff=0.35)
            self.play(GrowFromCenter(p), FadeIn(a, shift=DOWN * 0.1), FadeIn(d), run_time=0.7)
        hoje = fit(TC(tx["rodape"], 28, MUTED)).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(hoje))

    # 4 -----------------------------------------------------------------
    def snapshots(self):
        tx = TXT["snapshots"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        self.play(FadeIn(tt))

        commits = tamanho(tx["commits"], 3, "snapshots.commits")
        for i, n in enumerate((2, 2, 3)):
            tamanho(commits[i], n, f"snapshots.commits[{i}]")
        hashes = tamanho(tx["hashes"], 3, "snapshots.hashes")

        def chip(nome, cor):
            r = card(2.5, 0.5, cor, opacity=0.18, radius=0.1)
            return VGroup(r, fit(code(nome, 20), 2.3).move_to(r))

        xs = [-3.55, 0, 3.55]
        caixas, titulos = [], []
        for i, x in enumerate(xs):
            b = card(2.9, 3.0, FG, opacity=0.0).move_to([x, 0.4, 0])
            t = T(tx["rotulo_commit"].format(n=i + 1), 26, weight=BOLD).move_to(b.get_top() + DOWN * 0.4)
            caixas.append(b)
            titulos.append(t)

        def pos(i, k):
            return caixas[i].get_top() + DOWN * (1.0 + 0.65 * k)

        # commit 1: README (azul) e análise v1 (laranja)
        c1 = [chip(commits[0][0], BLUE).move_to(pos(0, 0)), chip(commits[0][1], ORANGE).move_to(pos(0, 1))]
        self.play(Create(caixas[0]), FadeIn(titulos[0]))
        self.play(FadeIn(c1[0]), FadeIn(c1[1]))

        # commit 2: README reaproveitado, análise nova (verde)
        self.next_slide(notes=tx["notas_commit2"])
        seta1 = Arrow(caixas[0].get_right(), caixas[1].get_left(), color=MUTED, buff=0.1)
        c2_readme = chip(commits[1][0], BLUE).move_to(pos(1, 0))
        c2_analise = chip(commits[1][1], GREEN).move_to(pos(1, 1))
        self.play(GrowArrow(seta1), Create(caixas[1]), FadeIn(titulos[1]))
        self.play(TransformFromCopy(c1[0], c2_readme))
        self.play(FadeIn(c2_analise, shift=UP * 0.2))
        self.play(Indicate(c2_analise, color=GREEN))
        legenda = fit(T(tx["legenda_reaproveita"], 26, MUTED)).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(legenda))

        # commit 3: os dois reaproveitados + arquivo novo (roxo)
        self.next_slide(notes=tx["notas_commit3"])
        seta2 = Arrow(caixas[1].get_right(), caixas[2].get_left(), color=MUTED, buff=0.1)
        c3 = [
            chip(commits[2][0], BLUE).move_to(pos(2, 0)),
            chip(commits[2][1], GREEN).move_to(pos(2, 1)),
            chip(commits[2][2], PURPLE).move_to(pos(2, 2)),
        ]
        self.play(GrowArrow(seta2), Create(caixas[2]), FadeIn(titulos[2]))
        self.play(TransformFromCopy(c2_readme, c3[0]), TransformFromCopy(c2_analise, c3[1]))
        self.play(FadeIn(c3[2], shift=UP * 0.2))

        self.next_slide(notes=tx["notas_hash"])
        rot_hashes = VGroup(*[code(h, 24, GIT).next_to(caixas[i], DOWN, buff=0.2) for i, h in enumerate(hashes)])
        nova = fit(T(tx["legenda_hash"], 26, MUTED)).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(rot_hashes, lag_ratio=0.3), Transform(legenda, nova))

    # 5 -----------------------------------------------------------------
    def diff(self):
        tx = TXT["diff"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        sub = fit(TC(tx["subtitulo"], 30)).next_to(tt, DOWN, buff=0.5)
        self.play(FadeIn(tt), FadeIn(sub))

        estilos = {  # tipo -> (cor do texto, fundo)
            "comando": (FG, None),
            "cabecalho": (MUTED, None),
            "removido": (RED, "#FBE3E3"),
            "adicionado": (GREEN, "#E2F5EA"),
        }
        bloco = VGroup()
        for linha in tx["linhas"]:
            if linha["tipo"] not in estilos:
                raise ValueError(f"textos.json: diff.linhas tipo '{linha['tipo']}' inválido; use {list(estilos)}.")
            cor, fundo = estilos[linha["tipo"]]
            t = code(linha["texto"], 30, cor)
            if fundo:
                r = Rectangle(width=8.5, height=t.height + 0.25, fill_color=fundo, fill_opacity=1, stroke_width=0)
                t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
                bloco.add(VGroup(r, t))
            else:
                bloco.add(t)
        fit(bloco.arrange(DOWN, aligned_edge=LEFT, buff=0.18), W - 1.6).next_to(sub, DOWN, buff=0.6)
        moldura = card(bloco.width + 0.6, bloco.height + 0.6, FG, opacity=0.03).move_to(bloco)
        self.play(Create(moldura))
        self.play(FadeIn(bloco, lag_ratio=0.25), run_time=2)

    # 6 -----------------------------------------------------------------
    def git_vs_github(self):
        tx = TXT["git_vs_github"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])

        def coluna(dados, cor):
            box = card(4.8, 3.6, cor)
            n = fit(T(dados["nome"], 40, cor, weight=BOLD), 4.4).move_to(box.get_top() + DOWN * 0.55)
            lista = fit(bullets(dados["itens"], 23, 0.3), 4.4).next_to(n, DOWN, buff=0.4)
            return VGroup(box, n, lista)

        git = coluna(tx["git"], GIT)
        hub = coluna(tx["github"], FG)
        VGroup(git, hub).arrange(RIGHT, buff=0.35).shift(DOWN * 0.1)

        self.play(FadeIn(tt))
        self.play(FadeIn(git, shift=RIGHT * 0.3))
        self.next_slide(notes=tx["notas_github"])
        self.play(FadeIn(hub, shift=LEFT * 0.3))
        self.next_slide(notes=tx["notas_analogia"])
        analogia = fit(TC(tx["analogia"], 28, MUTED)).to_edge(DOWN, buff=0.45)
        self.play(Write(analogia))

    # 7 -----------------------------------------------------------------
    def ciencia_de_dados(self):
        tx = TXT["ciencia_de_dados"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        cores = [BLUE, GREEN, PURPLE]
        motivos = tamanho(tx["motivos"], len(cores), "ciencia_de_dados.motivos")
        itens = VGroup()
        for motivo, cor in zip(motivos, cores):
            n = T(motivo["nome"], 34, cor, weight=BOLD)
            d = T(motivo["descricao"], 26, MUTED)
            itens.add(VGroup(n, d).arrange(DOWN, aligned_edge=LEFT, buff=0.12))
        fit(itens.arrange(DOWN, aligned_edge=LEFT, buff=0.5)).next_to(tt, DOWN, buff=0.8)
        self.play(FadeIn(tt))
        for it in itens:
            self.play(FadeIn(it, shift=RIGHT * 0.2), run_time=0.6)

        self.next_slide(notes=tx["notas_aviso"])
        aviso = fit(T(tx["aviso"], 34, RED, weight=BOLD))
        linhas_gi = tx["gitignore"]
        gi = VGroup(*[code(s, 28, MUTED if i == 0 else FG) for i, s in enumerate(linhas_gi)])
        gi.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        moldura = card(gi.width + 0.7, gi.height + 0.6, RED, opacity=0.05).move_to(gi)
        nb = fit(TC(tx["rodape"], 24, MUTED))
        VGroup(aviso, VGroup(moldura, gi), nb).arrange(DOWN, buff=0.4).next_to(tt, DOWN, buff=0.6)
        self.play(FadeOut(itens))
        self.play(FadeIn(aviso))
        self.play(Create(moldura), FadeIn(gi, lag_ratio=0.2))
        self.play(FadeIn(nb))

    # 8 -----------------------------------------------------------------
    def quatro_areas(self):
        tx = TXT["quatro_areas"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])

        xs = [-3.9, -1.3, 1.3, 3.9]
        divisa = 2.6  # fronteira entre seu computador e o GitHub
        regiao_local = Rectangle(width=W / 2 + divisa, height=6.0, fill_color=LOCAL_BG, fill_opacity=1, stroke_width=0)
        regiao_local.move_to([(divisa - W / 2) / 2, 0.0, 0])
        regiao_remota = Rectangle(width=W / 2 - divisa, height=6.0, fill_color=REMOTE_BG, fill_opacity=1, stroke_width=0)
        regiao_remota.next_to(regiao_local, RIGHT, buff=0)
        rot_local = T(tx["rotulo_local"], 20, MUTED)
        rot_local.move_to(regiao_local.get_corner(UP + LEFT) + RIGHT * (rot_local.width / 2 + 0.15) + DOWN * 0.25)
        rot_remoto = T(tx["rotulo_remoto"], 20, MUTED)
        rot_remoto.move_to(regiao_remota.get_corner(UP + LEFT) + RIGHT * (rot_remoto.width / 2 + 0.15) + DOWN * 0.25)

        cores = [ORANGE, BLUE, GREEN, PURPLE]
        areas = tamanho(tx["areas"], len(xs), "quatro_areas.areas")
        cabecalhos, vidas = VGroup(), VGroup()
        for x, n, cor in zip(xs, areas, cores):
            b = card(2.35, 0.95, cor, opacity=1, radius=0.12).move_to([x, 2.1, 0])
            t = fit(TC(n, 21, "#FFFFFF", buff=0.04, weight=BOLD), 2.15).move_to(b)
            cabecalhos.add(VGroup(b, t))
            vidas.add(Line([x, 1.6, 0], [x, -2.8, 0], color=MUTED, stroke_width=3))

        self.play(FadeIn(tt), FadeIn(regiao_local), FadeIn(regiao_remota), FadeIn(rot_local), FadeIn(rot_remoto))
        self.play(FadeIn(cabecalhos, lag_ratio=0.2), Create(vidas), run_time=1.5)

        arquivo = file_icon(FG, 0.35, 0.45).set_fill(FG, 0.9).set_z_index(5)
        legenda = None

        # geometria de cada passo, na ordem clone, add, commit, push, pull: (de, para, y, cor)
        geometria = [(3, 0, 1.0, PURPLE), (0, 1, 0.1, ORANGE), (1, 2, -0.8, BLUE), (2, 3, -1.7, GREEN), (3, 0, -2.5, PURPLE)]
        passos = tamanho(tx["passos"], len(geometria), "quatro_areas.passos")
        primeira = True
        for passo, (a, b, y, cor) in zip(passos, geometria):
            self.next_slide(notes=passo["notas"])
            ini, fim = [xs[a], y, 0], [xs[b], y, 0]
            seta = Arrow(ini, fim, buff=0.05, color=cor, stroke_width=10, max_tip_length_to_length_ratio=0.06)
            rot = code(passo["comando"], 22, cor, weight=BOLD).next_to(seta, UP, buff=0.05)
            nova = fit(T(passo["legenda"], 26)).to_edge(DOWN, buff=0.3)
            anims = [GrowArrow(seta), FadeIn(rot)]
            anims.append(FadeIn(nova) if primeira else Transform(legenda, nova))
            self.play(*anims)
            if primeira:
                legenda = nova
                primeira = False
            if arquivo not in self.mobjects:
                arquivo.move_to(ini)
                self.play(FadeIn(arquivo), run_time=0.3)
            else:
                self.play(arquivo.animate.move_to(ini), run_time=0.4)
            self.play(arquivo.animate.move_to(fim), run_time=1)

        self.next_slide(notes=tx["notas_status"])
        status = fit(T(tx["status"], 26, GIT, weight=BOLD)).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(arquivo), Transform(legenda, status))
        self.play(Circumscribe(cabecalhos, color=GIT, buff=0.15))

    # 9 -----------------------------------------------------------------
    def branches(self):
        tx = TXT["branches"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        self.play(FadeIn(tt))
        # passos na ordem: criar branch, commit, commit, merge
        p_switch, p_commit1, p_commit2, p_merge = tamanho(tx["passos"], 4, "branches.passos")

        y_main, y_feat = -0.4, 1.3
        c1, c2 = Dot([-4.2, y_main, 0], 0.2, color=GIT), Dot([-2.4, y_main, 0], 0.2, color=GIT)
        l12 = Line(c1, c2, color=GIT, stroke_width=6)
        main = tag(tx["branch_principal"], FG).next_to(c2, DOWN, buff=0.35)
        legenda = fit(code(tx["legenda_inicial"], 28)).to_edge(DOWN, buff=0.7)
        self.play(GrowFromCenter(c1), Create(l12), GrowFromCenter(c2))
        self.play(FadeIn(main), FadeIn(legenda))

        def passo(p):
            self.next_slide(notes=p["notas"])
            nova = fit(code(p["texto"], 28)).to_edge(DOWN, buff=0.7)
            return Transform(legenda, nova)

        feat = tag(tx["branch_nova"], BLUE).next_to(c2, UP, buff=0.35)
        self.play(passo(p_switch), FadeIn(feat))

        f1 = Dot([-0.6, y_feat, 0], 0.2, color=BLUE)
        l2f = Line(c2, f1, color=BLUE, stroke_width=6)
        self.play(passo(p_commit1))
        self.play(Create(l2f), GrowFromCenter(f1), feat.animate.next_to(f1, UP, buff=0.35))

        f2 = Dot([1.2, y_feat, 0], 0.2, color=BLUE)
        lff = Line(f1, f2, color=BLUE, stroke_width=6)
        self.play(passo(p_commit2))
        self.play(Create(lff), GrowFromCenter(f2), feat.animate.next_to(f2, UP, buff=0.35))
        self.play(Indicate(main, color=GREEN))

        m = Dot([3.0, y_main, 0], 0.2, color=GIT)
        l2m = Line(c2, m, color=GIT, stroke_width=6)
        lfm = Line(f2, m, color=BLUE, stroke_width=6)
        self.play(passo(p_merge))
        self.play(Create(l2m), Create(lfm), GrowFromCenter(m))
        self.play(main.animate.next_to(m, DOWN, buff=0.35))

    # 10 ----------------------------------------------------------------
    def github_flow(self):
        tx = TXT["github_flow"]
        self.limpar(notes=tx["notas"])
        tt = title(tx["titulo"])
        cores = [FG, BLUE, BLUE, PURPLE, GREEN, GIT]
        etapas = tamanho(tx["etapas"], len(cores), "github_flow.etapas")
        caixas = VGroup()
        for nome, cor in zip(etapas, cores):
            b = card(1.35, 1.0, cor, opacity=0.15)
            caixas.add(VGroup(b, fit(TC(nome, 21, cor, buff=0.04, weight=BOLD), 1.2).move_to(b)))
        fit(caixas.arrange(RIGHT, buff=0.42)).shift(UP * 0.3)
        setas = VGroup(
            *[Arrow(caixas[i].get_right(), caixas[i + 1].get_left(), buff=0.03, color=MUTED, stroke_width=5, max_tip_length_to_length_ratio=0.4) for i in range(len(caixas) - 1)]
        )
        self.play(FadeIn(tt))
        self.play(FadeIn(caixas, lag_ratio=0.2), Create(setas), run_time=2)

        caminho = VMobject().set_points_as_corners([c.get_bottom() + DOWN * 0.35 for c in caixas])
        ponto = Dot(caminho.get_start(), 0.12, color=GIT)
        nota = fit(TC(tx["rodape"], 26, MUTED)).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(ponto), FadeIn(nota))

        self.next_slide(loop=True, notes=tx["notas_loop"])
        self.play(MoveAlongPath(ponto, caminho), run_time=4)
        self.play(ponto.animate.move_to(caminho.get_start()), run_time=0.01)

    # 11 ----------------------------------------------------------------
    def repositorio(self):
        tx = TXT["repositorio"]
        self.limpar(notes=tx["notas"])
        t = fit(TC(tx["titulo"], 40, weight=BOLD)).to_edge(UP, buff=0.5)
        qr = ImageMobject(str(Path(__file__).parent / tx["qrcode"]))
        qr.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"])  # QR nítido, sem borrar
        qr.height = 5.5
        qr.next_to(t, DOWN, buff=0.4)
        moldura = card(qr.width + 0.25, qr.height + 0.25, FG, opacity=0, radius=0.12).move_to(qr)
        self.play(Write(t))
        self.play(FadeIn(qr), Create(moldura))
        if tx["legenda"]:
            leg = fit(code(tx["legenda"], 26, MUTED)).next_to(moldura, DOWN, buff=0.3)
            self.play(FadeIn(leg))
        self.wait(0.5)
