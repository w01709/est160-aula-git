"""Slides da parte teórica da aula de Git (manim-slides).

Renderizar:   manim-slides render --quality=m aula_git.py AulaGit  (960x720; use --quality=, -qh vira -h)
Apresentar:   manim-slides present AulaGit
Plano B HTML: manim-slides convert AulaGit aula_git.html --open

Só usa Text (Pango): não precisa de LaTeX.
"""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    ORIGIN,
    RIGHT,
    UP,
    AddTextLetterByLetter,
    Arrow,
    Circumscribe,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    GrowArrow,
    GrowFromCenter,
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


# ---------------------------------------------------------------- slides
class AulaGit(Slide):
    def construct(self):
        self.capa()
        self.abertura()
        self.historia()
        self.snapshots()
        self.diff()
        self.git_vs_github()
        self.ciencia_de_dados()
        self.quatro_areas()
        self.branches()
        self.github_flow()
        self.mao_na_massa()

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
        self.next_slide(notes="Apresentação rápida. Quem já usou git? Quem já perdeu um arquivo?")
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
        t = fit(T("EST160 - Aprendendo a usar o git", 56, weight=BOLD)).next_to(logo, DOWN, buff=0.6)
        sub = T("e versionando código sem medo", 32, MUTED).next_to(t, DOWN, buff=0.3)

        self.play(Create(linhas), *[GrowFromCenter(x) for x in (a, b, c, d)], run_time=1.5)
        self.play(Write(t), FadeIn(sub, shift=UP * 0.2))

        self.limpar(notes="Mapa da aula: ~25 min de teoria, depois prática.")

        tt = title("O que vamos ver hoje")
        mapa = bullets(
            [
                "Por que versionar código",
                "Como o git pensa: commits são snapshots",
                "Git não é GitHub",
                "Git na ciência de dados",
                "O fluxo de trabalho: add, commit, push, pull",
                "Branches e Pull Requests",
                "Mão na massa: do zero ao deploy",
            ]
        )
        fit(mapa).next_to(tt, DOWN, buff=0.6)
        self.play(FadeIn(tt))
        self.play(FadeIn(mapa, lag_ratio=0.15, shift=RIGHT * 0.2), run_time=2)

    # 2 -----------------------------------------------------------------
    def abertura(self):
        self.limpar(notes="Esperar a risada. Todo mundo já fez isso.")

        nomes = [
            "trabalho_final.ipynb",
            "trabalho_final_v2.ipynb",
            "trabalho_final_v2_corrigido.ipynb",
            "trabalho_final_v3_AGORA_VAI.ipynb",
            "trabalho_final_v3_AGORA_VAI_revisado.ipynb",
        ]
        linhas = VGroup()
        for n in nomes:
            icon = file_icon(ORANGE)
            linhas.add(VGroup(icon, code(n, 26).next_to(icon, RIGHT, buff=0.3)))
        fit(linhas.arrange(DOWN, aligned_edge=LEFT, buff=0.3)).move_to(UP * 0.8)

        for ln in linhas:
            self.play(FadeIn(ln, shift=DOWN * 0.2), run_time=0.45)

        self.next_slide()

        perguntas = VGroup(
            T("Qual é a versão certa?", 30, RED),
            T("O que mudou entre elas?", 30, RED),
            T("Como juntar o trabalho de 3 pessoas?", 30, RED),
        ).arrange(DOWN, buff=0.2).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(perguntas, lag_ratio=0.3), run_time=1.5)

        self.next_slide()
        resp = T("O git resolve isso.", 52, GIT, weight=BOLD)
        self.play(FadeOut(linhas), FadeOut(perguntas))
        self.play(Write(resp))

    # 3 -----------------------------------------------------------------
    def historia(self):
        self.limpar(notes="Só a ideia: git foi feito para um projeto enorme, com milhares de pessoas.")
        tt = title("De onde veio o git")
        eixo = Line(LEFT * (W / 2 - 0.5), RIGHT * (W / 2 - 0.5), color=MUTED, stroke_width=4).shift(DOWN * 0.2)
        marcos = [
            (-3.9, "1991", "Linux nasce"),
            (-1.3, "2002", "kernel adota o\nBitKeeper (pago)"),
            (1.3, "2005", "licença cortada:\nLinus cria o git"),
            (3.9, "2008", "nasce o\nGitHub"),
        ]
        self.play(FadeIn(tt), Create(eixo))
        for x, ano, txt in marcos:
            p = Dot([x, -0.2, 0], 0.13, color=GIT)
            a = T(ano, 34, GIT, weight=BOLD).next_to(p, UP, buff=0.3)
            d = TC(txt, 22, buff=0.06).next_to(p, DOWN, buff=0.35)
            self.play(GrowFromCenter(p), FadeIn(a, shift=DOWN * 0.1), FadeIn(d), run_time=0.7)
        hoje = TC("Hoje: padrão na indústria, na academia\ne na ciência de dados.", 28, MUTED).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(hoje))

    # 4 -----------------------------------------------------------------
    def snapshots(self):
        self.limpar()
        tt = title("Commit = um snapshot do projeto inteiro")
        self.play(FadeIn(tt))

        def chip(nome, cor):
            r = card(2.5, 0.5, cor, opacity=0.18, radius=0.1)
            return VGroup(r, code(nome, 20).move_to(r))

        xs = [-3.55, 0, 3.55]
        caixas, titulos = [], []
        for i, x in enumerate(xs):
            b = card(2.9, 3.0, FG, opacity=0.0).move_to([x, 0.4, 0])
            t = T(f"commit {i + 1}", 26, weight=BOLD).move_to(b.get_top() + DOWN * 0.4)
            caixas.append(b)
            titulos.append(t)

        def pos(i, k):
            return caixas[i].get_top() + DOWN * (1.0 + 0.65 * k)

        c1 = [chip("README.md   v1", BLUE).move_to(pos(0, 0)), chip("analise.py  v1", ORANGE).move_to(pos(0, 1))]
        self.play(Create(caixas[0]), FadeIn(titulos[0]))
        self.play(FadeIn(c1[0]), FadeIn(c1[1]))

        legenda = None
        self.next_slide(notes="Mudei só a análise. O README ficou igual.")
        seta1 = Arrow(caixas[0].get_right(), caixas[1].get_left(), color=MUTED, buff=0.1)
        c2_readme = chip("README.md   v1", BLUE).move_to(pos(1, 0))
        c2_analise = chip("analise.py  v2", GREEN).move_to(pos(1, 1))
        self.play(GrowArrow(seta1), Create(caixas[1]), FadeIn(titulos[1]))
        self.play(TransformFromCopy(c1[0], c2_readme))
        self.play(FadeIn(c2_analise, shift=UP * 0.2))
        self.play(Indicate(c2_analise, color=GREEN))
        legenda = fit(T("Arquivo igual → o git reaproveita, não copia de novo", 26, MUTED)).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(legenda))

        self.next_slide(notes="Novo arquivo de gráfico; os outros dois são reaproveitados.")
        seta2 = Arrow(caixas[1].get_right(), caixas[2].get_left(), color=MUTED, buff=0.1)
        c3 = [
            chip("README.md   v1", BLUE).move_to(pos(2, 0)),
            chip("analise.py  v2", GREEN).move_to(pos(2, 1)),
            chip("grafico.py  v1", PURPLE).move_to(pos(2, 2)),
        ]
        self.play(GrowArrow(seta2), Create(caixas[2]), FadeIn(titulos[2]))
        self.play(TransformFromCopy(c2_readme, c3[0]), TransformFromCopy(c2_analise, c3[1]))
        self.play(FadeIn(c3[2], shift=UP * 0.2))

        self.next_slide(notes="Cada snapshot ganha um código único (hash). É por ele que o git se refere aos commits.")
        hashes = VGroup(
            *[code(h, 24, GIT).next_to(caixas[i], DOWN, buff=0.2) for i, h in enumerate(["a3f9c1e", "7d02b4a", "e51c9f0"])]
        )
        nova = fit(T("Cada snapshot tem um código único: o hash", 26, MUTED)).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(hashes, lag_ratio=0.3), Transform(legenda, nova))

    # 5 -----------------------------------------------------------------
    def diff(self):
        self.limpar(notes="Por isso o git é rápido e leve com código: arquivos de texto, pequenos, que mudam pouco.")
        tt = title("E o diff?")
        sub = TC("Não fica guardado: o git calcula na hora,\ncomparando dois snapshots.", 30).next_to(tt, DOWN, buff=0.5)
        self.play(FadeIn(tt), FadeIn(sub))

        linhas = [
            ("$ git diff", FG, None),
            ("--- analise.py (commit 1)", MUTED, None),
            ("+++ analise.py (commit 2)", MUTED, None),
            ("-  media = soma / n", RED, "#FBE3E3"),
            ("+  media = np.mean(valores)", GREEN, "#E2F5EA"),
        ]
        bloco = VGroup()
        for s, cor, fundo in linhas:
            t = code(s, 30, cor)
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
        self.limpar()
        tt = title("Git não é GitHub")

        def coluna(nome, cor, itens):
            box = card(4.8, 3.6, cor)
            n = T(nome, 40, cor, weight=BOLD).move_to(box.get_top() + DOWN * 0.55)
            lista = fit(bullets(itens, 23, 0.3), 4.4).next_to(n, DOWN, buff=0.4)
            return VGroup(box, n, lista)

        git = coluna("git", GIT, ["programa no seu computador", "guarda o histórico (snapshots)", "funciona offline"])
        hub = coluna("GitHub", FG, ["site que hospeda repositórios", "backup e compartilhamento", "Pull Requests e revisão"])
        VGroup(git, hub).arrange(RIGHT, buff=0.35).shift(DOWN * 0.1)

        self.play(FadeIn(tt))
        self.play(FadeIn(git, shift=RIGHT * 0.3))
        self.next_slide()
        self.play(FadeIn(hub, shift=LEFT * 0.3))
        self.next_slide(notes="Alternativas ao GitHub: GitLab, Bitbucket. O git é o mesmo.")
        analogia = TC("git está para o GitHub\nassim como o e-mail está para o Gmail", 28, MUTED).to_edge(DOWN, buff=0.45)
        self.play(Write(analogia))

    # 7 -----------------------------------------------------------------
    def ciencia_de_dados(self):
        self.limpar()
        tt = title("Por que isso importa para nós")
        itens = VGroup()
        for nome, desc, cor in [
            ("Reprodutibilidade", "qual código gerou esse resultado?", BLUE),
            ("Colaboração", "trabalho em grupo sem trocar zip", GREEN),
            ("Portfólio", "seu GitHub é seu currículo técnico", PURPLE),
        ]:
            n = T(nome, 34, cor, weight=BOLD)
            d = T(desc, 26, MUTED)
            itens.add(VGroup(n, d).arrange(DOWN, aligned_edge=LEFT, buff=0.12))
        fit(itens.arrange(DOWN, aligned_edge=LEFT, buff=0.5)).next_to(tt, DOWN, buff=0.8)
        self.play(FadeIn(tt))
        for it in itens:
            self.play(FadeIn(it, shift=RIGHT * 0.2), run_time=0.6)

        self.next_slide(notes="Git é para código, não para dados. Dataset grande trava o repositório; .env vaza senha.")
        aviso = T("Mas git não é para dados", 34, RED, weight=BOLD)
        gi = VGroup(
            code("# .gitignore", 28, MUTED),
            code("dados/", 28),
            code("*.csv", 28),
            code(".venv/", 28),
            code(".env      # senhas!", 28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        moldura = card(gi.width + 0.7, gi.height + 0.6, RED, opacity=0.05).move_to(gi)
        nb = TC("notebooks funcionam,\nmas o diff é difícil de ler", 24, MUTED)
        VGroup(aviso, VGroup(moldura, gi), nb).arrange(DOWN, buff=0.4).next_to(tt, DOWN, buff=0.6)
        self.play(FadeOut(itens))
        self.play(FadeIn(aviso))
        self.play(Create(moldura), FadeIn(gi, lag_ratio=0.2))
        self.play(FadeIn(nb))

    # 8 -----------------------------------------------------------------
    def quatro_areas(self):
        self.limpar()
        tt = title("Onde o seu código mora")

        xs = [-3.9, -1.3, 1.3, 3.9]
        divisa = 2.6  # fronteira entre seu computador e o GitHub
        regiao_local = Rectangle(width=W / 2 + divisa, height=6.0, fill_color=LOCAL_BG, fill_opacity=1, stroke_width=0)
        regiao_local.move_to([(divisa - W / 2) / 2, 0.0, 0])
        regiao_remota = Rectangle(width=W / 2 - divisa, height=6.0, fill_color=REMOTE_BG, fill_opacity=1, stroke_width=0)
        regiao_remota.next_to(regiao_local, RIGHT, buff=0)
        rot_local = T("seu computador", 20, MUTED).move_to(regiao_local.get_corner(UP + LEFT) + RIGHT * 1.1 + DOWN * 0.25)
        rot_remoto = T("GitHub", 20, MUTED).move_to(regiao_remota.get_corner(UP + LEFT) + RIGHT * 0.5 + DOWN * 0.25)

        nomes = [("Pasta de\ntrabalho", ORANGE), ("Stage\n(seleção)", BLUE), ("Repositório\nlocal", GREEN), ("Repositório\nremoto", PURPLE)]
        cabecalhos, vidas = VGroup(), VGroup()
        for x, (n, cor) in zip(xs, nomes):
            b = card(2.35, 0.95, cor, opacity=1, radius=0.12).move_to([x, 2.1, 0])
            t = fit(T(n, 21, "#FFFFFF", weight=BOLD), 2.15).move_to(b)
            cabecalhos.add(VGroup(b, t))
            vidas.add(Line([x, 1.6, 0], [x, -2.8, 0], color=MUTED, stroke_width=3))

        self.play(FadeIn(tt), FadeIn(regiao_local), FadeIn(regiao_remota), FadeIn(rot_local), FadeIn(rot_remoto))
        self.play(FadeIn(cabecalhos, lag_ratio=0.2), Create(vidas), run_time=1.5)

        arquivo = file_icon(FG, 0.35, 0.45).set_fill(FG, 0.9).set_z_index(5)
        legenda = None

        passos = [
            # (comando, de, para, y, cor, legenda, nota)
            ("git clone", 3, 0, 1.0, PURPLE, "Baixa o repositório para o seu computador (uma vez só)", "Clone: traz tudo do GitHub."),
            ("git add", 0, 1, 0.1, ORANGE, "Seleciona o que vai entrar no próximo snapshot", "Stage é só uma seleção: escolho o que vai no snapshot."),
            ("git commit", 1, 2, -0.8, BLUE, "Registra o snapshot, com uma mensagem explicando o porquê", "Commit é local! Ainda não foi para o GitHub."),
            ("git push", 2, 3, -1.7, GREEN, "Envia seus snapshots (commits) para o GitHub", "Agora sim está no GitHub."),
            ("git pull", 3, 0, -2.5, PURPLE, "Traz os snapshots novos do GitHub (de colegas, ou de um merge)", "Pull: o caminho de volta."),
        ]
        primeira = True
        for cmd, a, b, y, cor, txt, nota in passos:
            self.next_slide(notes=nota)
            ini, fim = [xs[a], y, 0], [xs[b], y, 0]
            seta = Arrow(ini, fim, buff=0.05, color=cor, stroke_width=10, max_tip_length_to_length_ratio=0.06)
            rot = code(cmd, 22, cor, weight=BOLD).next_to(seta, UP, buff=0.05)
            nova = fit(T(txt, 26)).to_edge(DOWN, buff=0.3)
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

        self.next_slide(notes="git status é o 'onde estou?'. Rodem sempre, antes e depois de tudo.")
        status = fit(T("git status: mostra em que área cada arquivo está", 26, GIT, weight=BOLD)).to_edge(DOWN, buff=0.3)
        self.play(FadeOut(arquivo), Transform(legenda, status))
        self.play(Circumscribe(cabecalhos, color=GIT, buff=0.15))

    # 9 -----------------------------------------------------------------
    def branches(self):
        self.limpar()
        tt = title("Branches: linhas do tempo paralelas")
        self.play(FadeIn(tt))

        y_main, y_feat = -0.4, 1.3
        c1, c2 = Dot([-4.2, y_main, 0], 0.2, color=GIT), Dot([-2.4, y_main, 0], 0.2, color=GIT)
        l12 = Line(c1, c2, color=GIT, stroke_width=6)
        main = tag("main", FG).next_to(c2, DOWN, buff=0.35)
        legenda = code("main: a versão que está no ar", 28).to_edge(DOWN, buff=0.7)
        self.play(GrowFromCenter(c1), Create(l12), GrowFromCenter(c2))
        self.play(FadeIn(main), FadeIn(legenda))

        def passo(texto, nota=""):
            self.next_slide(notes=nota)
            nova = fit(code(texto, 28)).to_edge(DOWN, buff=0.7)
            return Transform(legenda, nova)

        feat = tag("feature/nova-cor", BLUE).next_to(c2, UP, buff=0.35)
        self.play(passo("$ git switch -c feature/nova-cor", "Criar branch é barato: só um nome apontando para um snapshot."), FadeIn(feat))

        f1 = Dot([-0.6, y_feat, 0], 0.2, color=BLUE)
        l2f = Line(c2, f1, color=BLUE, stroke_width=6)
        self.play(passo('$ git commit -m "muda a cor de fundo"'))
        self.play(Create(l2f), GrowFromCenter(f1), feat.animate.next_to(f1, UP, buff=0.35))

        f2 = Dot([1.2, y_feat, 0], 0.2, color=BLUE)
        lff = Line(f1, f2, color=BLUE, stroke_width=6)
        self.play(passo('$ git commit -m "ajusta o título"', "A main não foi tocada. O que está no ar continua funcionando."))
        self.play(Create(lff), GrowFromCenter(f2), feat.animate.next_to(f2, UP, buff=0.35))
        self.play(Indicate(main, color=GREEN))

        m = Dot([3.0, y_main, 0], 0.2, color=GIT)
        l2m = Line(c2, m, color=GIT, stroke_width=6)
        lfm = Line(f2, m, color=BLUE, stroke_width=6)
        self.play(passo("Pull Request aprovado → merge na main", "O merge junta as duas linhas. Na prática faremos pelo GitHub."))
        self.play(Create(l2m), Create(lfm), GrowFromCenter(m))
        self.play(main.animate.next_to(m, DOWN, buff=0.35))

    # 10 ----------------------------------------------------------------
    def github_flow(self):
        self.limpar()
        tt = title("O fluxo que vamos usar")
        etapas = [("main", FG), ("branch", BLUE), ("commits", BLUE), ("Pull\nRequest", PURPLE), ("merge", GREEN), ("deploy", GIT)]
        caixas = VGroup()
        for nome, cor in etapas:
            b = card(1.35, 1.0, cor, opacity=0.15)
            caixas.add(VGroup(b, fit(T(nome, 21, cor, weight=BOLD), 1.2).move_to(b)))
        fit(caixas.arrange(RIGHT, buff=0.42)).shift(UP * 0.3)
        setas = VGroup(
            *[Arrow(caixas[i].get_right(), caixas[i + 1].get_left(), buff=0.03, color=MUTED, stroke_width=5, max_tip_length_to_length_ratio=0.4) for i in range(len(caixas) - 1)]
        )
        self.play(FadeIn(tt))
        self.play(FadeIn(caixas, lag_ratio=0.2), Create(setas), run_time=2)

        caminho = VMobject().set_points_as_corners([c.get_bottom() + DOWN * 0.35 for c in caixas])
        ponto = Dot(caminho.get_start(), 0.12, color=GIT)
        nota = TC("É assim em empresas, em projetos open source\ne nos seus trabalhos em grupo.", 26, MUTED).to_edge(DOWN, buff=0.8)
        self.play(FadeIn(ponto), FadeIn(nota))

        self.next_slide(loop=True, notes="Ficar falando sobre o fluxo enquanto o ponto percorre.")
        self.play(MoveAlongPath(ponto, caminho), run_time=4)
        self.play(ponto.animate.move_to(caminho.get_start()), run_time=0.01)

    # 11 ----------------------------------------------------------------
    def mao_na_massa(self):
        self.limpar(notes="Transição para a prática. Deixar o fluxograma do Excalidraw aberto.")
        t = T("Agora, mão na massa", 60, weight=BOLD).shift(UP * 1.2)
        terminal = card(W - 1.0, 1.4, FG, opacity=0.92, radius=0.12).next_to(t, DOWN, buff=0.8)
        cmd = fit(code("$ git clone github.com/turma/aula-git", 30, "#E8E8E8"), W - 1.6).move_to(terminal)
        self.play(Write(t))
        self.play(FadeIn(terminal))
        self.play(AddTextLetterByLetter(cmd), run_time=2)
        self.wait(0.5)
