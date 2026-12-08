Farei uma apresentação hoje sobre o git, ensinando o básico da ferramenta para estudantes calouros passarem a utilizá-la no dia-a-dia.

Pensei, primeiramente, em separar a apresentação em duas partes uma teórica (mais curta) e uma prática (mais longa).
A teórica teria como foco principal, apresentar visualmente o funcionamento do git, com foco em uso de comandos, passando por:
- Mapa da apresentação (tópicos abordados)
- História e motivação da criação do git (1 slide)
- Por que git funciona bem com código (blobs e diffs) e a arquitetura brilhante da ferramenta
- Diferença entre git e GitHub (1 slides)
- Importância para nós, cientistas de dados (1 slide)
- Apresentãção da estrutura do fluxo de trabalho no git, em fluxogramas ![exemplo](image.bmp) (2 slides)
- Apresentação básica do que é o Vercel, e para que serve

Depois, passar para uma parte prática da aula. Nela, criarei um projeto do zero, escreverei um código bem simples e farei meus primeiros commits. Depois, apresentarei o CI/CD no vercel free, prática de deploy interessante para mostrar para os alunos.
- Download, login e credenciais (git config)
- Criando o primeiro repositório (mostrando no GitHub)
- Clonando e fazendo o primeiro commit (git clone)
- Criando minha própria branch (git checkout -b)
- Vendo onde estou e o que mudou (git status), escrevendo um pouco de código e vendo novamente (git status + git diff)
- Adicionando código no stage (git add) e explicando que o stage é, basicamente, uma seleção
- Commitando código (git commit -m)
- Enviando código para o remoto, no caso, GitHub (git push -u)
Parte 2 da parte 2:
- Criando uma branch develop (git checkout -b)
- Mostrando o que muda no git status
- Escrevendo mais código nela
- Dando push na develop (git push)
- Conectando o Vercel no repositório do GitHub
- Separando branches main e develop em dois deploys diferentes
- Mostrando os dois deploys separados, e o que muda entre cada
- Abrindo um pull request e fazendo um code review
- Realizando um merge para a main
- Mostrando no vercel que os dois deploys estão iguais
- Voltando para o editor de código, dando git checkout main e sincronizando com o remoto (git pull)

- Que tal usar manim-slides?
- Trazer gráficos e focar em partes mais visuais/intuitivas.
- Terminal não chama muita atenção, o que faço para prender a atenção, para além de fazer uma apresentação com animações?
