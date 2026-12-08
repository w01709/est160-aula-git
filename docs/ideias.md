# Aula de Git para calouros: documento de referência

> Documento vivo. Registra o que foi decidido, por que, e o que ainda está em aberto.
> Atualizado em 2026-12-08 (dia da aula).

## 1. Contexto e restrições

| Item | Decisão |
|---|---|
| Público | Calouros de Ciência de Dados, sem experiência com git |
| Objetivo | Saírem capazes de usar o fluxo básico (clone → branch → add → commit → push → PR → merge → pull) no dia a dia |
| Duração | 1h30 a 2h no total |
| Preparo | **A aula é hoje.** Tudo o que exigir aprender ferramenta nova está fora |
| Participação | Alunos **só assistem**; praticam depois com um roteiro/cheatsheet |
| Editor dos alunos | VS Code |
| Editor do apresentador | Zed (familiaridade). Ver ponto de atenção na seção 3 |
| Projeto da demo | Página **HTML simples**, publicada no Vercel |
| Material de apoio | Fluxograma no Excalidraw, aberto durante toda a parte prática |

Princípio que guia os cortes: **cada minuto da aula deve mostrar algo que o aluno vai repetir na próxima semana.** O que é curiosidade vai para um slide de "para saber mais".

## 2. Decisão: manim-slides? **Sim** (revisada: a primeira recomendação era não usar)

A recomendação inicial foi não usar, por causa do prazo. Pedro decidiu seguir com manim-slides, com uma página HTML simples de slides como saída se não desse certo. A versão foi gerada e renderizou sem erros.

**Arquivos**
- `aula_git.py`: cena única `AulaGit`, com um método por slide. Só layout, cores e animação. Usa só `Text` (Pango), sem LaTeX.
- `textos.json`: **todos os textos e notas do apresentador**, um bloco por slide, na ordem da apresentação. Para mudar uma frase, edite só este arquivo e renderize de novo. O bloco `_leia_me` no topo lista as regras: `\n` quebra a linha, e algumas listas têm tamanho fixo (o render para com uma mensagem clara se o tamanho mudar).
- **Proporção 4:3** (o apresentador usa essa tela): quadro de 10,67 × 8 unidades; a largura em pixels acompanha a qualidade (`-ql` = 640×480, `--quality=m` = 960×720, padrão adotado). Textos largos passam pelo helper `fit()`, que encolhe o que não cabe.
- **Vocabulário**: usar "snapshot" (não "foto") em slides e falas; a tradução literal soava estranha.
- `requirements.txt`: `manim 0.22.1` + `manim-slides[pyside6] 5.7.1`, instalados em `.venv` (Python 3.14).
- Saídas ignoradas pelo git: `media/`, `slides/` (vídeos + `AulaGit.json`), `aula_git.html` + `aula_git_assets/` (o HTML precisa da pasta junto).

**Comandos** (PowerShell, na raiz do repositório)

```powershell
.venv\Scripts\manim-slides render --quality=m aula_git.py AulaGit   # 960x720, 4:3 (use --quality=; -qh vira -h)
.venv\Scripts\manim-slides present AulaGit                  # apresenta (setas/espaço avançam; F = tela cheia)
.venv\Scripts\manim-slides convert AulaGit aula_git.html --open   # plano B: abre no navegador
```

Use `-ql` no lugar de `--quality=m` para testar mudanças rápido. Resolução final em 720p (não 1080p): renderiza bem mais rápido e o projetor não mostra diferença; dá para reeditar várias vezes.

**Conteúdo gerado (31 passos, ~11 slides)**: capa, mapa, abertura `trabalho_final_v3_AGORA_VAI`, linha do tempo (1991/2002/2005/2008), commits como snapshots (arquivo reaproveitado + hash), diff calculado na hora, git × GitHub, ciência de dados + `.gitignore`, as 4 áreas com o arquivo "andando" a cada comando (clone/add/commit/push/pull + `git status`), branches (switch → 2 commits → merge), GitHub Flow com animação em loop, slide final com o **QR code do repositório** (`assets/qrcode_repositorio.png`, caminho e título em `textos.json` → `repositorio`; `legenda` opcional mostra o link em texto embaixo do QR).
Cada `next_slide` traz **notas do apresentador** (`notes=`), visíveis no `manim-slides present`.

**Aviso no `present`: `could not find any MFT for the given media type`**
Linhas como `[av1_mf ...] could not create MFT` e `[h264_mf ...] MFT name: 'H264 Encoder MFT'` são log do FFmpeg embutido no Qt (PySide6). Ao abrir o player, ele consulta os codificadores do Windows Media Foundation; o AV1 não existe na máquina e o aviso aparece. Não é erro dos slides: os vídeos são H.264 e não usam AV1.
- Se o `present` abre e toca: ignorar.
- Se travar ou não abrir: usar o backend nativo do Windows no Qt, antes de apresentar: `$env:QT_MEDIA_BACKEND = "windows"` (não testado aqui).
- Saída garantida: o plano B em HTML não usa Qt.
- O `present` lê `slides/AulaGit.json`, não o `.py`: renderizar antes de apresentar. `python aula_git.py` sozinho não faz nada.

**Riscos e mitigação**
- Os slides são vídeos: editar um texto exige renderizar de novo. Revisar tudo **antes** da aula.
- Plano B: o `aula_git.html` roda em qualquer navegador, sem Python. Copiar para um pendrive/nuvem.
- No `present`, cada slide congela no último quadro. A cena força uma pausa curta antes de cada `next_slide`, para o quadro final não sair incompleto.

**Complementos ao vivo** (continuam valendo)
- [learngitbranching.js.org](https://learngitbranching.js.org/?NODEMO) em modo sandbox, se quiser responder perguntas sobre branches de improviso.
- `git log --oneline --graph --all` na prática mostra o mesmo grafo dos slides, no repositório real.

## 3. Decisão: terminal ou interface gráfica? **Terminal como protagonista, interface como espelho.**

Argumentos a favor do terminal como foco:
- Os comandos são o vocabulário comum: documentação, Stack Overflow, respostas de IA, tutoriais e servidores/clusters falam em `git add`, não em "clique no +".
- Cada comando corresponde a uma seta do fluxograma: o mapa mental se forma direto.
- Independe de editor: resolve a diferença Zed (apresentador) × VS Code (alunos).

Por que não só terminal: terminal parado é visualmente pobre e esconde o estado. Então:
- **Tela dividida**: editor + terminal à esquerda, fluxograma do Excalidraw à direita.
- Depois de cada comando, mostrar o efeito no **painel de Git do editor** (arquivos mudando de "Changes" para "Staged") e apontar no fluxograma onde o código está agora ("você está aqui").
- `git status` como bordão: rodar antes e depois de tudo. É o comando que mais vai salvar os calouros.

**Ponto de atenção sobre Zed:** os alunos vão procurar no VS Code os botões que você clicar no Zed e não vão achar. Mitigação: na demo, fazer tudo pelo terminal e usar o painel do Zed só para olhar. No fechamento, um slide com print do painel **Source Control do VS Code** mapeando botão → comando (`+` = `git add`, ✓ = `git commit`, "Sync" = `pull` + `push`).

Alternativas gráficas para citar em 1 linha no fechamento: painel Source Control do VS Code e extensão Git Graph; GitHub Desktop para quem travar no terminal.

## 4. Parte teórica (~25 min, ~10 slides)

| # | Slide | Tempo | Observação |
|---|---|---|---|
| 1 | Mapa da aula | 1 min | |
| 2 | Abertura: `trabalho_final_v3_AGORA_VAI_revisado.ipynb` | 2 min | Problema que todos já viveram. Prende mais que a história |
| 3 | História e motivação (Linus, kernel, 2005) | 2 min | 1 slide, 3 frases |
| 4 | Como o git pensa: commits são **snapshots** do projeto, identificadas por hash | 3 min | **Corrigir a ideia de "blobs e diffs"**, ver abaixo |
| 5 | Git ≠ GitHub | 2 min | Git = ferramenta local; GitHub = onde o repositório remoto mora + colaboração (PR) |
| 6 | Por que importa para cientistas de dados | 3 min | Reprodutibilidade, colaboração, portfólio. **Git não é para dados**: datasets, `.venv` e `.env` vão no `.gitignore`; notebooks geram diffs feios |
| 7–8 | As 4 áreas e os comandos (fluxograma) | 6 min | Construir seta a seta |
| 9 | Branches: linhas do tempo paralelas | 4 min | Ao vivo no learngitbranching sandbox |
| 10 | Transição: "agora vamos fazer de verdade" | – | Deixar o fluxograma aberto |

**Correção técnica importante (slide 4):** o git **não** guarda diffs. Ele guarda *snapshots*: cada commit aponta para uma árvore de arquivos (blobs), e arquivo que não mudou é reaproveitado pelo mesmo hash. O diff é **calculado na hora** em que você pede (`git diff`). Compressão por deltas existe, mas só como otimização interna de armazenamento (packfiles). Para calouros basta: "commit = snapshot do projeto inteiro; git é esperto e não duplica o que não mudou".

**Removido da teoria:** slide "o que é o Vercel". Vai para a prática, explicado na hora em que for usado (just-in-time; slide antes da hora é esquecido até lá).

### Fluxograma para a prática: `docs/fluxograma.excalidraw` (feito)

Substitui o `image.bmp` (referência antiga, com o typo "Reomte" e comandos que não aparecem na demo). Fica aberto na metade direita da tela durante toda a prática.

Como abrir: [excalidraw.com](https://excalidraw.com) → menu ☰ → **Abrir** (Ctrl+O) → escolher o arquivo. Ou a extensão *Excalidraw* no VS Code. O arquivo fica só no seu navegador; não é enviado a lugar nenhum.

Conteúdo:
1. **Onde o seu código mora**: as 4 áreas (pasta de trabalho, stage, repositório local, remoto), com o fundo dividido em "seu computador" × "GitHub", e só os comandos da demo: `git clone`, `git add`, `git commit -m`, `git push`, `git pull`. Embaixo, uma caixa com os comandos de consulta: `git status`, `git diff`, `git log --oneline --graph`.
2. **Branch, Pull Request e deploy**: o grafo `main` × `feature/nova-cor`, com os passos numerados de 1 a 5 no próprio grafo e em caixas embaixo (`git switch -c`, `add`/`commit`, `git push -u origin`, PR → revisão → merge, `git switch main` + `git pull`). Mostra onde o Vercel entra: **preview** ao dar push na branch e **produção** depois do merge.

Uso em aula: depois de cada comando, apontar a seta correspondente ("você está aqui"). O estilo é o traço à mão do Excalidraw, e os rótulos de comando usam fonte monoespaçada. Os fundos das regiões estão travados (cadeado) para não serem arrastados sem querer.

## 5. Parte prática (~55 min, demo ao vivo)

Fluxo de trabalho: **GitHub Flow** (main + branch de feature + PR). Sem `develop`.

### Antes da aula (checklist, nada disso acontece ao vivo)

- [ ] Git instalado, `git config --global user.name/user.email` já feito (com e-mail pessoal/acadêmico, não o corporativo).
- [ ] Autenticado no GitHub (Git Credential Manager ou `gh auth login`): **nenhum token ou senha aparece na tela**.
- [ ] Conta no Vercel já ligada ao GitHub.
- [ ] Perfil de navegador limpo (sem abas, e-mails, notificações pessoais ou de trabalho). Notificações do SO desligadas.
- [ ] Fonte do terminal/editor ≥ 20pt, tema claro (projetor), prompt mostrando a branch atual.
- [ ] Nome do repositório e HTML inicial definidos (ver abaixo).
- [ ] **Repositório "plano B"** já pronto e deployado, para pular etapas se algo quebrar (internet, Vercel lento).
- [ ] Cola impressa ou numa segunda tela com a sequência exata de comandos.
- [ ] Gerador de QR code à mão para a URL do Vercel.

### Roteiro

| Bloco | Tempo | O que mostrar | Comandos |
|---|---|---|---|
| A. Setup | 3 min | Mostrar que já está configurado; explicar o que é o `config` | `git --version`, `git config --global --list` |
| B. Repositório | 5 min | Criar no GitHub **com README**, copiar URL, clonar, abrir no Zed | `git clone <url>`, `cd` |
| C. Primeiro ciclo | 12 min | Criar `index.html`. Status → add → status → commit → log → push. **Repetir o ciclo uma 2ª vez, rápido**: repetição fixa | `git status`, `git diff`, `git add`, `git commit -m`, `git log --oneline`, `git push` |
| D. Vercel | 8 min | O que é o Vercel (aqui, não na teoria). Importar repositório, deploy. **QR code na tela, alunos abrem no celular** | – |
| E. Branch + PR | 15 min | Criar branch, mudar algo bem visível (cor de fundo, título). Push → Vercel gera **preview automático** da branch. Comparar produção × preview no celular. Abrir PR, olhar "Files changed", comentar, merge. Produção muda no celular dos alunos | `git switch -c feature/nova-cor`, `git push -u origin feature/nova-cor` |
| F. Sincronizar | 3 min | Voltar para a main e trazer o merge | `git switch main`, `git pull`, `git log --oneline --graph --all` |
| G. (Opcional) Conflito | 8 min | Só se sobrar tempo. Editar a mesma linha no GitHub web e localmente, `git pull`, resolver no editor | `git pull`, `git add`, `git commit` |
| H. Fechamento | 5 min | Cheatsheet, print VS Code botão→comando, próximos passos, perguntas | – |

### O que foi cortado e por quê

| Item original | Decisão | Motivo |
|---|---|---|
| Download/instalação ao vivo | Cortado (pré-aula) | Tempo morto, risco de falha, não ensina git |
| Branch `develop` + configurar 2 deploys separados no Vercel | **Cortado** | Git Flow é excessivo para calouros. O Vercel já cria preview automático para toda branch/PR: mesma lição (ambiente de teste × produção) com metade dos passos e sem configuração |
| Criar branch logo depois do clone, antes do 1º commit | Reordenado | Primeiro o ciclo básico na main (fixa add/commit/push), depois branch como "próximo nível" |
| `git checkout -b` | Trocado por `git switch -c` | Comando moderno, nome explica o que faz. Citar que tutoriais antigos usam `checkout` |
| "Fazer code review" do próprio PR | Ajustado | O GitHub não deixa aprovar o próprio PR. Mostrar "Files changed" + comentário. Melhor ainda: chamar um colega/monitor como colaborador e ele aprova ao vivo |
| Slide do Vercel na teoria | Movido para o bloco D | Just-in-time |

### Dicas para a prática não ficar maçante

1. **Celular dos alunos como segunda tela.** O QR code do Vercel transforma uma demo passiva em algo que acontece no aparelho deles. O momento do merge, em que a página muda no celular de todo mundo, é o clímax da aula.
2. **Mudanças visíveis.** Trocar cor de fundo, título, emoji. Nada de "adicionei um comentário no código".
3. **Pergunte antes de executar.** "O que o `git status` vai mostrar agora?" Mão levantada, depois roda. Transforma o assistir em prever.
4. **Errar de propósito, uma vez.** Ex.: commitar esquecendo um arquivo, ou tentar `git push` de uma branch nova sem `-u`. Ler a mensagem de erro em voz alta: ensina que o git explica o que fazer.
5. **"Você está aqui".** Depois de cada comando, apontar no fluxograma do Excalidraw em qual área o código está.
6. **Personalizar a página.** Nome da turma, uma piada interna, a data. Eles se importam mais com a página deles.
7. **Ritmo.** Não digitar HTML ao vivo: ter os trechos prontos para colar. Digitar só os comandos git (são o que interessa).
8. **Duas pausas para perguntas**: depois do bloco C e depois do bloco E.

## 6. Material para os alunos levarem

- Cheatsheet de 1 página: os ~10 comandos da aula + o fluxograma.
- Link do repositório da demo (com o histórico de commits/PR como exemplo).
- Exercício para casa (substitui a prática em sala): fazer o mesmo fluxo num repositório próprio. Opcional: abrir um PR no repositório da demo adicionando o próprio nome na página.
- "Para saber mais": learngitbranching (níveis), Pro Git (livro gratuito), GitHub Desktop.

## 7. Pendências

- [ ] Decidir nome do repositório e o conteúdo inicial do `index.html`.
- [x] Fluxograma da prática (`docs/fluxograma.excalidraw`).
- [x] Montar os ~10 slides da teoria (`aula_git.py`, manim-slides).
- [ ] Revisar o texto dos slides e assistir ao `present` inteiro uma vez.
- [ ] Testar o QR code do último slide com o celular, projetado (conferir se abre o repositório certo).
- [ ] Testar o fluxo inteiro uma vez antes da aula, cronometrando (principalmente o tempo de deploy do Vercel).
- [ ] Confirmar se há colega/monitor para aprovar o PR ao vivo.
- [ ] Decidir se o bloco G (conflito) entra.

## Histórico de decisões

- 2026-12-08: manim-slides descartado (prazo + custo/benefício). Terminal como foco com painel do editor e fluxograma como espelho visual. Branch `develop` e deploys separados substituídos por GitHub Flow + preview automático do Vercel. Alunos só assistem; HTML simples como projeto.
- 2026-12-08: decisão sobre manim-slides revertida a pedido do Pedro: slides da teoria feitos em manim-slides (`aula_git.py`), com export HTML como plano B.
- 2026-12-08: slides convertidos para 4:3 (tela do apresentador) e "fotos" trocado por "snapshots" em todo o material.
- 2026-12-08: textos e notas dos slides movidos para `textos.json`; `aula_git.py` só lê o arquivo. Render final em 720p (`--quality=m`).
- 2026-12-08: fluxograma da prática criado em `docs/fluxograma.excalidraw` (4 áreas + branch/PR/deploy), substituindo o `image.bmp`.
- 2026-12-08: último slide trocado de "mão na massa" para o QR code do repositório da apresentação.
