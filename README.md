# janioanselmo.github.io

## PT-BR

Site pessoal de Jânio Anselmo, no visual das páginas do Omphys. **No ar desde 28/12/2026:** <https://janioanselmo.github.io/>

- Ver: abrir `docs/index.html` no navegador.
- Páginas, em português e inglês: geral, SearchArticle, ISF Analyzer, ScreenChurch e OrganizeInvoices. O Omphys entra só na página geral, com ligação para o site dele.
- Só projetos pessoais públicos. Nada da ENSA Tecnologia, que tem site próprio.
- Imagens: as telas do SearchArticle, do ISF Analyzer e do ScreenChurch são reais, com sinal, letra e músicas inventados nos dois últimos. A do Omphys é um resultado dele. Os desenhos são feitos em `source/content.py`. Os programas em destaque ficam em `FEATURED`.
- Padrão das páginas de programa: abertura com imagem (`opening`), funções em cartões (`cards`), tabela (`specs`) e instalação. Letras pequenas, fundo branco com verde leve.
- Página inicial: foto, currículo e números na abertura (contados das listas), depois programas, pesquisa, publicações e trajetória. `SELECTED` escolhe as publicações à vista; as outras abrem em "Ver as outras". O nome do autor e o tipo (revista, congresso, preprint) saem de `paper` e `kind`.
- Mudar um texto ou incluir um projeto: editar `source/content.py` (português e inglês lado a lado) e rodar `python source/build.py`.
- `docs/` é gerado, menos `docs/assets/`. O GitHub Pages publica a pasta `docs/` do ramo `main`.
- Nada de senha, dado de cliente, defeito de segurança ou código de repositório privado.

## English

Personal site of Jânio Anselmo, in the style of the Omphys pages. **Online since 28 December 2026:** <https://janioanselmo.github.io/>

- View: open `docs/index.html` in the browser.
- Pages, in Portuguese and English: general, SearchArticle, ISF Analyzer, ScreenChurch and OrganizeInvoices. Omphys appears only on the general page, with a link to its own site.
- Public personal projects only. Nothing from ENSA Tecnologia, which has its own site.
- Images: only the SearchArticle one is a screenshot. The ISF Analyzer and ScreenChurch drawings are made in `source/content.py` and say so in the caption.
- Home page: portrait, résumé and numbers at the top (counted from the lists), then programs, research, publications and background. `SELECTED` picks the publications in view; the rest open under "See the other". The author's name and the type (journal, conference, preprint) come from `paper` and `kind`.
- Change a text or add a project: edit `source/content.py` (Portuguese and English side by side) and run `python source/build.py`.
- Pictures: the SearchArticle, ISF Analyzer and ScreenChurch windows are real, with a made-up signal, lyrics and songs in the last two. The Omphys one is a result of the program. The featured programs are in `FEATURED`.
- Standard for the program pages: opening with a picture (`opening`), functions in cards (`cards`), table (`specs`) and installation. Small type, white background with light green.
- `docs/` is generated, except `docs/assets/`. GitHub Pages serves the `docs/` folder of `main`.
- No passwords, customer data, security defects or code from private repositories.
