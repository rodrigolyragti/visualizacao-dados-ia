# -*- coding: utf-8 -*-
"""Gera a página de apoio ao curso Tratamento e Visualização de Dados com IA.

Como usar (precisa do Python 3 instalado):
    python _fonte/build.py
O script lê:
  - _fonte/curso.json               -> dados do curso e das aulas
  - _fonte/exercicios.json          -> enunciados das atividades (D01, L01, V01, P01...)
  - _fonte/quiz.json                -> perguntas do quiz
  - _fonte/slides/aula-NN.html  -> os slides de cada aula (só as <section>)
  - _fonte/paginas/*.html           -> Início, Antes do curso, Aulas, Projeto e Recursos
e grava os arquivos .html na pasta do site.
"""
import json, os, html, re

TEMA_HTML = """<div class="tema" role="group" aria-label="Tema de cores">
      <button type="button" data-tema="claro" aria-pressed="false" title="Tema claro" aria-label="Tema claro"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M4.2 4.2l1.8 1.8M18 18l1.8 1.8M2 12h2.5M19.5 12H22M4.2 19.8 6 18M18 6l1.8-1.8"/></svg></button>
      <button type="button" data-tema="escuro" aria-pressed="false" title="Tema escuro" aria-label="Tema escuro"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11Z"/></svg></button>
      <button type="button" data-tema="sistema" aria-pressed="false" title="Igual ao sistema" aria-label="Tema igual ao do sistema"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/></svg></button>
    </div>"""

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(AQUI)
PASTA = "aulas"          # pasta das aulas no site
CURTO = "Dados com IA"       # nome curto usado no topo e nos títulos

def ler(caminho):
    with open(os.path.join(AQUI, caminho), encoding="utf-8") as f:
        return f.read()

def ler_icones():
    """Lê icones.svg sem o bloco <metadata> (não precisa ir para cada página)."""
    svg = ler("icones.svg")
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    return svg.replace(' xmlns:c2pa="http://c2pa.org/manifest"', "")

def gravar(rel, texto):
    destino = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)
    print("gerado:", rel)

CURSO = json.loads(ler("curso.json"))
EXS = json.loads(ler("exercicios.json"))
QUIZ = json.loads(ler("quiz.json"))
AULAS = CURSO["aulas"]
URL = CURSO["url"].rstrip("/")

MENU = [
    ("Início", "index.html"),
    ("Antes do curso", "antes-do-curso.html"),
    ("Aulas", PASTA + "/index.html"),
    ("Projeto", "projeto.html"),
    ("Gráficos", "graficos.html"),
    ("Quiz", "quiz.html"),
    ("Recursos", "recursos.html"),
]

ICONES = ler_icones()
ICONE_RE = re.compile(r"\{i:([a-z]+)\}")

def icone(m):
    return '<svg class="ic"><use href="#i-%s"/></svg>' % m.group(1)

def cabecalho(raiz, titulo, descricao, atual, caminho, corpo_attr=""):
    itens = "".join(
        '<a href="{r}{h}"{c}>{t}</a>'.format(r=raiz, h=h, t=t, c=' aria-current="page"' if h == atual else "")
        for t, h in MENU)
    return """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{prof}">
<meta name="theme-color" content="#032a77">
<link rel="canonical" href="{url}/{caminho}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{url}/assets/img/og.png">
<meta property="og:image:alt" content="Tratamento e Visualização de Dados com IA · Prof. Rodrigo Lyra · Treina Recife">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{raiz}assets/img/favicon.png">
<link rel="stylesheet" href="{raiz}assets/css/fontes.css">
<link rel="stylesheet" href="{raiz}assets/css/site.css">
<script src="{raiz}assets/js/tema.js"></script>
</head>
<body{attr}>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo">
  <div class="container">
    <a class="marca" href="{raiz}index.html"><img src="{raiz}assets/img/treina-recife.png" alt="Treina Recife">
      <span>{curto}<small>Prof. Rodrigo Lyra · Treina Recife</small></span></a>
    <button class="menu-botao" type="button" aria-expanded="false" aria-controls="menu">Menu ☰</button>
    <nav class="menu" id="menu" aria-label="Principal">{itens}</nav>
    {tema}
  </div>
</header>
<main id="conteudo">
""".format(titulo=html.escape(titulo), desc=html.escape(descricao), prof=CURSO["professor"], url=URL,
           caminho=caminho.replace("index.html", ""), raiz=raiz, attr=corpo_attr, itens=itens, curto=CURTO, tema=TEMA_HTML)

def rodape(raiz):
    return """</main>
<footer class="rodape">
  <div class="container">
    <div class="esq"><img src="{raiz}assets/img/treina-recife.png" alt="Treina Recife">
      <div><strong>{titulo}</strong><br>{prof} · Treina Recife</div></div>
    <div>Dúvidas? Pergunte no grupo da turma no WhatsApp.<br>
      <a href="https://github.com/rodrigolyragti" rel="noopener">GitHub do professor</a> ·
      <a href="https://www.instagram.com/treina_recife/" rel="noopener">@treina_recife</a> ·
      <a href="https://treinarecife.com.br" rel="noopener">treinarecife.com.br</a></div>
  </div>
</footer>
<script src="{raiz}assets/js/realce.js"></script>
<script src="{raiz}assets/js/site.js"></script>
</body>
</html>
""".format(raiz=raiz, prof=CURSO["professor"], titulo=CURSO["titulo"])

def obrigatorios(aula):
    return [e for e in aula["exercicios"] if not e.endswith("*")]

def progresso_modulo():
    return ",".join("aula-%s:%d" % (a["num"], len(obrigatorios(a))) for a in AULAS)

def lista_aulas(raiz):
    itens = []
    for a in AULAS:
        dados = dict(raiz=raiz, n=a["num"], titulo=html.escape(a["titulo"]), resumo=html.escape(a["resumo"]),
                     tot=len(obrigatorios(a)), pasta=PASTA)
        if a.get("status", "disponivel") == "disponivel":
            itens.append("""<li><a class="aula-item" href="{raiz}{pasta}/aula-{n}/index.html" data-progresso-aula="aula-{n}" data-total="{tot}">
  <span class="mini"><b>{n}</b><img src="{raiz}assets/img/aulas/aula-{n}.svg" alt=""></span>
  <span><h3>{titulo}</h3><p>{resumo}</p></span>
  <span class="selo">{tot} atividades</span></a></li>""".format(**dados))
        else:
            itens.append("""<li><div class="aula-item bloqueada">
  <span class="mini"><b>{n}</b><img src="{raiz}assets/img/aulas/aula-{n}.svg" alt=""></span>
  <span><h3>{titulo}</h3><p>{resumo}</p></span>
  <span class="selo breve">🔒 em breve</span></div></li>""".format(**dados))
    itens.append("""<li><div class="aula-item fim"><span class="mini">🏆</span>
  <span><h3>Curso concluído</h3><p>Projeto apresentado, frequência de 75% e o mínimo da rubrica: certificado garantido.</p></span></div></li>""")
    return '<ol class="aulas">' + "\n".join(itens) + "</ol>"

def tabela_perguntas():
    linhas = "".join('<tr><td><b>{c}</b></td><td>{t}</td><td>{p}</td></tr>'.format(c=c, t=html.escape(t), p=html.escape(p))
                     for c, t, p in CURSO["perguntas"])
    return '<div class="tabela-rolagem"><table class="tabela"><thead><tr><th>Nº</th><th>Tema</th><th>Pergunta de negócio</th></tr></thead><tbody>%s</tbody></table></div>' % linhas

def tabela_rubrica():
    linhas = "".join('<tr{o}><td><b>{c}</b>{tag}</td><td>{m}</td><td>{e}</td></tr>'.format(
        c=html.escape(r["criterio"]), m=html.escape(r["minimo"]), e=html.escape(r["evidencia"]),
        o=' class="obrig"' if r.get("obrigatorio") else "", tag=' <span class="etiqueta">obrigatório</span>' if r.get("obrigatorio") else "")
        for r in CURSO["rubrica"])
    return '<div class="tabela-rolagem"><table class="tabela"><thead><tr><th>Critério</th><th>Mínimo esperado</th><th>Onde fica a evidência</th></tr></thead><tbody>%s</tbody></table></div>' % linhas

def substituir(texto, raiz):
    return (texto.replace("{{RAIZ}}", raiz)
                 .replace("{{LISTA_AULAS}}", lista_aulas(raiz))
                 .replace("{{PROGRESSO_MODULO}}", progresso_modulo())
                 .replace("{{TOTAL_AULAS}}", str(len(AULAS)))
                 .replace("{{CARGA}}", CURSO["carga_horaria"])
                 .replace("{{PERGUNTAS}}", tabela_perguntas())
                 .replace("{{RUBRICA}}", tabela_rubrica())
                 .replace("{{TOTAL_QUIZ}}", str(len(QUIZ))))

def com_icones(conteudo):
    if "{i:" in conteudo:
        conteudo = ICONES + ICONE_RE.sub(icone, conteudo)
    return conteudo

# ---------- páginas simples ----------
PAGINAS = [
    ("index.html", "inicio.html", CURSO["titulo"] + " · " + CURSO["professor"], CURSO["descricao"]),
    ("antes-do-curso.html", "antes-do-curso.html", "Antes do curso: contas e nivelamento · " + CURTO, "Crie as contas Google e Claude e faça o nivelamento de Google Planilhas (30 a 40 minutos) antes da primeira aula."),
    ("projeto.html", "projeto.html", "Projeto integrador · " + CURTO, "Como funciona o projeto integrador em duplas: perguntas de negócio, planilha modelo, rubrica de avaliação e apresentação."),
    ("recursos.html", "recursos.html", "Recursos e glossário · " + CURTO, "Bases para baixar, fórmulas essenciais do Google Planilhas, modelos de prompt para o Claude, guia de gráficos e glossário."),
    ("graficos.html", "graficos.html", "Galeria de gráficos · " + CURTO, "Dez padrões de visualização de dados com exemplos: quando usar, quando evitar e como fazer no Google Planilhas."),
    (PASTA + "/index.html", "modulo.html", "Aulas do curso · " + CURTO, "As quatro aulas do curso Tratamento e Visualização de Dados com IA, com slides, fórmulas, prompts e atividades."),
]
for destino, fonte, titulo, desc in PAGINAS:
    raiz = "../" * destino.count("/")
    conteudo = com_icones(substituir(ler("paginas/" + fonte), raiz))
    gravar(destino, cabecalho(raiz, titulo, desc, destino, destino) + conteudo + rodape(raiz))

# ---------- quiz ----------
def pagina_quiz():
    from collections import Counter
    aulas = {a["num"]: a["titulo"].split(":")[0] for a in AULAS}
    dados = json.dumps(QUIZ, ensure_ascii=False).replace("</", "<\\/")
    corpo = """<section class="cab-aula"><div class="container"><div>
<span class="etiqueta">quiz</span>
<h1>Quiz do curso</h1>
<p>São {total} perguntas para treinar o que vimos nas aulas: múltipla escolha, verdadeiro ou falso e leitura de fórmula. Escolha uma aula, responda e veja a explicação de cada resposta.</p>
</div></div></section>
<div class="container qz-area">
<noscript><p class="nota">Ative o JavaScript para usar o quiz.</p></noscript>
<div id="quiz" aria-live="polite"></div>
</div>
<script type="application/json" id="quiz-dados">{dados}</script>
<script type="application/json" id="quiz-aulas">{aulas}</script>
<script src="assets/js/quiz.js"></script>
""".format(total=len(QUIZ), dados=dados, aulas=json.dumps(aulas, ensure_ascii=False))
    return cabecalho("", "Quiz · " + CURTO, "Quiz com %d perguntas sobre tratamento e visualização de dados com IA, separadas por aula, com correção e explicação." % len(QUIZ), "quiz.html", "quiz.html") + corpo + rodape("")
gravar("quiz.html", pagina_quiz())

PASSO_RE = re.compile(r'(<div class="passo(?: [^"]*)?"[^>]*>)(.*?)(</div>)', re.S)
INICIO_RE = re.compile(r'^\s*(<span class="(?:bola[^"]*|num)"[^>]*>.*?</span>)', re.S)
FIM_RE = re.compile(r'(<span class="num"[^>]*>[^<]*</span>)\s*$', re.S)

def embrulhar_passo(m):
    abre, miolo, fecha = m.group(1), m.group(2), m.group(3)
    ini = INICIO_RE.match(miolo)
    a = ini.group(1) if ini else ""
    resto = miolo[ini.end():] if ini else miolo
    fim = FIM_RE.search(resto)
    z = fim.group(1) if fim else ""
    meio = resto[:fim.start()] if fim else resto
    if not meio.strip():
        return m.group(0)
    return abre + a + '<span class="tx">' + meio.strip() + '</span>' + z + fecha

def montar_slides(a, raiz):
    n = a["num"]
    fonte = ler("slides/aula-%s.html" % n).replace("{{RAIZ}}", raiz)
    rodape = ('<img class="s-logo" src="%sassets/img/treina-recife.png" alt="Treina Recife">' % raiz +
              '<footer class="s-rodape"><span>Prof. Rodrigo Lyra ©</span><span>@treina_recife</span><span>treinarecife.com.br</span></footer>')
    partes = []
    for m in re.finditer(r'<section class="slide([^"]*)"([^>]*)>(.*?)</section>', fonte, re.S):
        classes, attrs, miolo = m.group(1), m.group(2), m.group(3)
        at = dict(re.findall(r'data-(\w+)="([^"]*)"', attrs))
        extra = re.sub(r'\s*data-\w+="[^"]*"', "", attrs)
        if "secao" in classes:
            partes.append('<section class="slide%s"%s>%s%s</section>' % (classes, extra, miolo, rodape))
            continue
        cab = '<div class="s-cab">'
        if at.get("n"):
            cab += '<span class="n">%s</span>' % at["n"]
        cab += '<div><span class="rot">%s</span><h2>%s</h2></div></div>' % (at.get("rot", ""), at.get("titulo", ""))
        corpo = '<div class="corpo%s">%s</div>' % ((" " + at["corpo"]) if at.get("corpo") else "", miolo)
        partes.append('<section class="slide%s"%s>%s%s%s</section>' % (classes, extra, cab, corpo, rodape))
    corpo = ICONE_RE.sub(icone, "\n".join(partes))
    corpo = PASSO_RE.sub(embrulhar_passo, corpo)
    temas = a.get("temas_capa", [])
    capa = """<section class="slide capa">
  <div class="capa-cod">=SE(dado_limpo;
    analisar();
    "voltar e limpar")</div>
  <div class="capa-esq">
    <img class="marca" src="{raiz}assets/img/marca-treina-branca.png" alt="Treina Recife">
    <div class="chip"><i>{{i:grid}}</i> Aula {n} · {curto}</div>
    <h1 class="h1-dados">Tratamento e<br><span>Visualização</span><br>de Dados com IA</h1>
    <p class="sub">{titulo}</p>
  </div>
  <div class="capa-mao">Organize<br>Limpe<br>Analise<br>Comunique</div>
  <div class="capa-dir">
    <img class="foto" src="{raiz}assets/img/rodrigo.png" alt="Prof. Rodrigo Lyra">
    <div class="nome">Prof. Rodrigo Lyra</div>
    <div class="cargo">Professor e Consultor de Dados e Automação</div>
  </div>
  <div class="capa-temas">{temas}</div>
  <footer class="s-rodape"><span>Prof. Rodrigo Lyra ©</span><span>@treina_recife</span><span>treinarecife.com.br</span></footer>
</section>
""".format(raiz=raiz, n=n, titulo=html.escape(a["titulo"]), curto=CURTO,
           temas="".join('<span>{i:%s} %s</span>' % (ic, html.escape(t)) for ic, t in temas))
    capa = ICONE_RE.sub(icone, capa)
    return """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Slides · Aula {n} · {titulo}</title>
<link rel="icon" href="../../assets/img/favicon.png">
<link rel="stylesheet" href="../../assets/css/fontes.css">
<link rel="stylesheet" href="../../assets/css/slides.css">
<script src="../../assets/js/tema.js"></script>
</head>
<body>
{icones}
<div class="s-barra"><i></i></div>
<div class="s-relogio" hidden></div>
<main class="palco"><div class="deck">
{capa}{slides}
</div></main>
<a class="s-fechar" href="index.html" data-s-fechar aria-label="Fechar os slides e voltar para a aula" title="Fechar (Esc)"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></a>
<button class="s-nav ant" type="button" data-s-voltar aria-label="Slide anterior">‹</button>
<button class="s-nav prox" type="button" data-s-avancar aria-label="Próximo slide">›</button>
<div class="s-ui">
  <a href="index.html">← <span class="rotulo-bt">voltar para a aula</span></a>
  <span class="esp"></span>
  <span class="atalhos">← → · Esc fechar · N notas</span>
  <button class="bt ferr" type="button" data-s-tela aria-label="Tela cheia" title="Tela cheia (F)"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg><span class="rotulo-ferr" data-rotulo>Tela cheia</span></button>
  <button class="bt ferr" type="button" data-s-crono aria-pressed="false" aria-label="Cronômetro" title="Cronômetro (T)"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 2M9.5 2.5h5M19 6l1.5-1.5"/></svg><span class="rotulo-ferr" data-crono-txt>Cronômetro</span></button>
  <a class="bt ferr" href="../../downloads/slides/aula-{n}.pdf" download="Slides - Aula {n} - {titulo_arq}.pdf" aria-label="Baixar os slides em PDF" title="Baixar os slides em PDF"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg><span class="rotulo-ferr">Baixar PDF</span></a>
  {tema_html}
  <button class="bt" type="button" data-s-voltar aria-label="Slide anterior">‹ <span class="rotulo-bt">Anterior</span></button>
  <span class="s-contador"></span>
  <button class="bt" type="button" data-s-avancar aria-label="Próximo slide"><span class="rotulo-bt">Próximo</span> ›</button>
</div>
<script src="../../assets/js/realce.js"></script>
<script src="../../assets/js/slides.js"></script>
</body>
</html>
""".format(n=n, titulo=html.escape(a["titulo"]), titulo_arq=html.escape(re.sub(r'[\\/:*?"<>|]+', "-", a["titulo"]).strip()), icones=ICONES, capa=capa, slides=corpo, tema_html=TEMA_HTML)

# ---------- aulas ----------
def bloco_exercicio(eid):
    opcional = eid.endswith("*")
    cod = eid.rstrip("*")
    ex = EXS[cod]
    confira = '<p class="confira">✔ <strong>Confira:</strong> %s</p>' % ex["confira"] if ex.get("confira") else ""
    return """<li class="ex" data-ex="{id}"{opc}>
  <div><span class="cod">{cod}</span><strong>{t}</strong>{estrela}<p>{corpo}</p>{confira}</div>
  <div class="ex-acoes"><button class="marcar" type="button" aria-pressed="false">marcar como feita</button></div>
</li>""".format(id=eid, opc=" data-opcional" if opcional else "", cod=cod, t=html.escape(ex["t"]),
                 estrela='<span class="opc">★ opcional</span>' if opcional else "", corpo=ex["body"], confira=confira)

def bloco_codigo(c):
    titulo = html.escape(c["titulo"])
    if c.get("tipo") == "prompt":
        return '<h3><span class="etq-prompt">prompt</span> %s</h3>\n<pre class="prompt"><code>%s</code></pre>\n%s' % (
            titulo, html.escape(c["codigo"]), ('<p class="obs">%s</p>\n' % c["obs"]) if c.get("obs") else "")
    return '<h3><span class="etq-formula">fórmula</span> %s</h3>\n<pre><code>%s</code></pre>\n%s' % (
        titulo, html.escape(c["codigo"]), ('<p class="obs">%s</p>\n' % c["obs"]) if c.get("obs") else "")

for i, a in enumerate(AULAS):
    n = a["num"]
    raiz = "../../"
    caminho = "%s/aula-%s/index.html" % (PASTA, n)
    ant = AULAS[i - 1] if i > 0 else None
    prox = AULAS[i + 1] if i + 1 < len(AULAS) else None
    obr = obrigatorios(a)
    opc = len(a["exercicios"]) - len(obr)
    vimos = "".join("<li>%s</li>" % t for t in a["vimos"])
    codigos = "".join(bloco_codigo(c) for c in a["codigos"])
    exs = "\n".join(bloco_exercicio(e) for e in a["exercicios"])
    nav_ant = '<a class="botao secundario" href="../aula-%s/index.html">← Aula %s</a>' % (ant["num"], ant["num"]) if ant else '<a class="botao secundario" href="../../antes-do-curso.html">← Antes do curso</a>'
    nav_prox = '<a class="botao primario" href="../aula-%s/index.html">Aula %s →</a>' % (prox["num"], prox["num"]) if prox else '<a class="botao primario" href="../../projeto.html">Projeto integrador →</a>'
    base = a.get("base")
    botao_base = '<a class="botao secundario" href="../../downloads/%s" download>Baixar a base (.xlsx)</a>' % base["arquivo"] if base else ""
    texto_base = ('<div class="dica"><strong>Base desta aula:</strong> %s <a href="../../downloads/%s" download>%s</a>. '
                  'No Google Drive: <em>Novo → Upload de arquivo</em>, depois clique com o botão direito no arquivo → <em>Abrir com → Planilhas Google</em>.</div>'
                  % (html.escape(base["descricao"]), base["arquivo"], base["arquivo"])) if base else ""
    corpo = """
<section class="cab-aula"><div class="container"><div>
  <div class="migalhas"><a href="../index.html">{curto}</a> · aula {n} de {tot}</div>
  <h1>{titulo}</h1>
  <p>{desc}</p>
  <div class="meta"><span>3 horas</span><span>{nobr} atividades{nopc}</span><span>slides em HTML</span><span>entrega: {entrega}</span></div>
  <div class="acoes">
    <a class="botao primario" href="slides.html">▶ Abrir os slides</a>
    <a class="botao secundario" href="#atividades">Atividades</a>
    <a class="botao secundario" href="#formulas">Fórmulas e prompts</a>
    <a class="botao secundario" href="../../quiz.html#aula-{n}">Quiz da aula</a>
    {botao_base}
  </div></div>
  <div class="ilustra"><img src="../../assets/img/aulas/aula-{n}.svg" alt=""></div>
</div></section>
<div class="container layout-aula">
<div class="conteudo">
  <section id="vimos"><h2>O que vimos na aula</h2>
    <div class="frase"><span class="lamp">💡</span><div><strong>Em uma frase</strong><p>{frase}</p></div></div>
    <ul class="vimos">{vimos}</ul></section>
  <section id="formulas"><h2>Fórmulas e prompts da aula</h2>
    <p>As fórmulas estão no padrão do <strong>Google Planilhas em português</strong>: nomes de funções em português e <code>;</code> separando os argumentos. Os prompts são modelos para colar no Claude: troque o que está entre colchetes e <strong>nunca</strong> cole dados pessoais.</p>
    {codigos}</section>
  <section id="atividades"><h2>Atividades da aula</h2>
    <p>Faça pelo menos as {nobr} obrigatórias. As marcadas com ★ são opcionais, para quem quer ir além. A marcação não vale nota: serve só para você acompanhar seu progresso.</p>
    {texto_base}
<ul class="ex-lista">{exs}</ul>
  </section>
  <section id="quiz"><h2>Quiz da aula</h2>
    <p>Teste o que ficou da aula com {nquiz} perguntas de múltipla escolha, verdadeiro ou falso e leitura de fórmula. Cada resposta vem com a explicação.</p>
    <p><a class="botao primario" href="../../quiz.html#aula-{n}">Fazer o quiz da aula {n} →</a></p>
  </section>
  <section id="metodo"><h2>O método em cinco passos</h2>
    <p>Vale para os exercícios, para o projeto e para o seu trabalho. Repita sempre na mesma ordem.</p>
    <ol><li><strong>Pergunta.</strong> Que decisão os dados vão ajudar a tomar? Sem pergunta, a análise não tem fim.</li>
    <li><strong>Proteja o original.</strong> Duplique a aba e trabalhe na cópia. A aba Original nunca é alterada.</li>
    <li><strong>Diagnostique.</strong> Procure os quatro tipos de problema: duplicatas, formatação inconsistente, valores ausentes e erros de registro.</li>
    <li><strong>Trate e confira.</strong> Corrija com fórmulas ou ferramentas, com ou sem ajuda do Claude, e teste cada fórmula em poucas linhas antes de aplicar na base inteira.</li>
    <li><strong>Analise e comunique.</strong> Tabela dinâmica para os números, gráfico para mostrar e uma frase com a conclusão.</li></ol>
  </section>
  <section id="travou"><h2>Travou? Faça nesta ordem</h2>
    <ol><li><strong>Leia a mensagem de erro</strong> (o Google Planilhas mostra os códigos em inglês). <code>#NAME?</code>: nome de função errado (em inglês quando deveria ser em português, ou o contrário, como em <code>UNIQUE</code>; sem acento; ou <code>,</code> no lugar de <code>;</code>). <code>#VALUE!</code>: a fórmula recebeu texto onde esperava número. <code>#REF!</code>: a referência aponta para uma célula que não existe mais. <code>#N/A</code>: a busca não encontrou o valor.</li>
    <li><strong>Peça ao Claude para explicar.</strong> Cole a fórmula e a mensagem de erro, diga que usa o Google Planilhas em português e peça a explicação, não só a correção. Sem dados pessoais.</li>
    <li><strong>Compare com os slides e pergunte no grupo da turma.</strong> Mande o print da fórmula e do erro e conte o que você já tentou.</li></ol>
  </section>
  <section id="revisar"><h2>Slides para revisão</h2>
    <p>Os slides são uma página web: use <kbd>→</kbd> e <kbd>←</kbd> para navegar, <kbd>F</kbd> para tela cheia. Para guardar em PDF, abra os slides e use <kbd>Ctrl</kbd> + <kbd>P</kbd> → “Salvar como PDF”.</p>
    <p><a class="botao secundario" href="slides.html">Abrir os slides da aula {n}</a></p>
  </section>
  <div class="nav-aulas">{nav_ant}{nav_prox}</div>
</div>
<aside>
  <div class="painel"><h3>Seu progresso</h3>
    <p class="sem-js aviso-js">Ative o JavaScript para marcar seu progresso.</p>
    <div class="com-js" hidden><div class="grande" data-contador>0 / {nobr}</div>
    <div class="progresso"><i data-barra></i></div>
    <div class="status" data-status>Ainda não começou</div></div>
  </div>
  <div class="painel"><h3>Nesta página</h3><ol>
    <li><a href="#vimos">O que vimos</a></li><li><a href="#formulas">Fórmulas e prompts</a></li>
    <li><a href="#atividades">Atividades</a></li><li><a href="#quiz">Quiz</a></li><li><a href="#metodo">Método</a></li><li><a href="#travou">Travou?</a></li><li><a href="#revisar">Slides</a></li></ol></div>
</aside>
</div>
""".format(n=n, tot=len(AULAS), titulo=html.escape(a["titulo"]), desc=html.escape(a["descricao"]), nobr=len(obr), curto=CURTO,
           nopc=(" + %d opcionais" % opc) if opc else "", entrega=html.escape(a["entrega"]),
           nquiz=sum(1 for q in QUIZ if q["aula"] == n), vimos=vimos, frase=html.escape(a["frase"]), codigos=codigos, exs=exs,
           botao_base=botao_base, texto_base=texto_base, nav_ant=nav_ant, nav_prox=nav_prox)
    gravar(caminho, cabecalho(raiz, "Aula %s · %s · %s" % (n, a["titulo"], CURTO), a["descricao"], PASTA + "/index.html", caminho,
                              ' data-aula="aula-%s"' % n) + corpo + rodape(raiz))
    gravar("%s/aula-%s/slides.html" % (PASTA, n), montar_slides(a, raiz))

# ---------- página 404, sitemap ----------
RAIZ_ABS = "/" + URL.split("/", 3)[3].strip("/") + "/" if URL.count("/") >= 3 else "/"
corpo_404 = """<section class="cab-aula"><div class="container"><div>
<span class="etiqueta">página não encontrada</span>
<h1>Ops! Esta página não existe</h1>
<p>O endereço pode ter mudado ou ter sido digitado com algum erro. Use os botões abaixo para voltar.</p>
<div class="acoes">
  <a class="botao primario" href="{r}index.html">Ir para o início</a>
  <a class="botao secundario" href="{r}{p}/index.html">Ver as aulas</a>
  <a class="botao secundario" href="{r}projeto.html">Projeto</a>
</div></div></div></section>
""".format(r=RAIZ_ABS, p=PASTA)
gravar("404.html", cabecalho(RAIZ_ABS, "Página não encontrada · " + CURTO, "Página não encontrada.", "", "404.html").replace('<link rel="canonical" href="%s/404.html">\n' % URL, '<meta name="robots" content="noindex">\n') + corpo_404 + rodape(RAIZ_ABS))

paginas_mapa = ["", "antes-do-curso.html", PASTA + "/", "projeto.html", "quiz.html", "recursos.html", "graficos.html"] + ["%s/aula-%s/" % (PASTA, a["num"]) for a in AULAS]
gravar("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
       "".join("  <url><loc>%s/%s</loc></url>\n" % (URL, c) for c in paginas_mapa) + "</urlset>\n")
# ---------- endereços antigos (antes "encontros") redirecionam para as aulas ----------
def redirecionar(rel, destino):
    gravar(rel, '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                '<meta http-equiv="refresh" content="0; url=%s"><link rel="canonical" href="%s/%s">'
                '<title>Página movida</title><script>location.replace("%s" + location.hash)</script></head>'
                '<body><p>Esta página mudou de endereço: <a href="%s">abrir a nova página</a>.</p></body></html>\n'
                % (destino, URL, destino.replace("../", ""), destino, destino))
redirecionar("encontros/index.html", "../%s/index.html" % PASTA)
for a in AULAS:
    for arq in ("index.html", "slides.html"):
        redirecionar("encontros/encontro-%s/%s" % (a["num"], arq), "../../%s/aula-%s/%s" % (PASTA, a["num"], arq))

print("pronto.")
