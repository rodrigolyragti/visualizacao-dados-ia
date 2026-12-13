# Tratamento e Visualização de Dados com IA

Página de apoio ao curso **Tratamento e Visualização de Dados com Inteligência Artificial** que o Prof. Rodrigo Lyra ministra na Treina Recife: 4 aulas presenciais de 3 horas, com Google Planilhas e Claude.

🌐 **Site:** https://rodrigolyragti.github.io/visualizacao-dados-ia/

## O que tem no site

- Página de cada aula com resumo, fórmulas, prompts e atividades (com marcação de progresso)
- Slides em HTML: ← → para navegar, F tela cheia, T cronômetro, N notas, Ctrl+P para salvar em PDF
- Quiz com perguntas de cada aula, com correção e explicação
- Antes do curso: contas Google e Claude e nivelamento de planilha
- Projeto integrador: perguntas de negócio, planilha modelo e rubrica
- Galeria de gráficos: 10 padrões de visualização com exemplos da base, quando usar e quando evitar
- Recursos: bases para baixar, fórmulas essenciais, modelos de prompt, guia de gráficos e glossário
- Tema claro, escuro ou igual ao do sistema

## Para o professor: como editar

O conteúdo fica na pasta `_fonte`:

| Arquivo | O que tem |
|---|---|
| `curso.json` | dados do curso, das aulas, das perguntas de negócio e da rubrica |
| `slides/aula-NN.html` | os slides de cada aula |
| `paginas/*.html` | Início, Antes do curso, Aulas, Projeto, Recursos e Galeria de gráficos |
| `exercicios.json` | enunciados das atividades (D01…, L01…, V01…, P01…) |
| `quiz.json` | perguntas do quiz |

Depois de editar, gere as páginas de novo (precisa do Python 3):

```
python _fonte/build.py
python _fonte/gerar_pdfs.py
```

O segundo comando refaz os PDFs dos slides (`downloads/slides/aula-NN.pdf`), que os alunos baixam pelo botão **Baixar PDF** da barra dos slides. Ele precisa do Playwright (`pip install playwright` e `python -m playwright install chromium`). Só é preciso rodá-lo quando algum slide mudar.

As bases em `downloads/` são geradas pelo script do professor (fora deste repositório), junto com os gabaritos. **Não publique os gabaritos aqui:** o repositório é público.

## Licença

- Conteúdo didático (textos, slides, atividades, quiz e bases fictícias): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br)
- Código do site (`build.py`, JS e CSS): [MIT](CODIGO-MIT.txt)
- Marcas da Treina Recife, foto do professor e fontes não estão incluídas nessas licenças. Detalhes em [LICENSE.md](LICENSE.md).
