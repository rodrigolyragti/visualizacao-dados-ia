/* Realce simples de fórmulas de planilha nos blocos <pre><code>.
   Funções em laranja, textos entre aspas em verde, células e intervalos em azul.
   Blocos de prompt (<pre class="prompt">) ficam sem cor. */
(function () {
  var re = new RegExp("(\\/\\/[^\\n]*)|(\"(?:[^\"])*\")|(=?[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9.]*(?=\\())|(\\$?[A-Z]{1,2}\\$?\\d*:\\$?[A-Z]{1,2}\\$?\\d*|\\b\\$?[A-Z]{1,2}\\$?\\d+\\b|'[^'\\n]+'!|\\b[A-Za-zÀ-ú_]+!)|(\\b\\d+(?:[.,]\\d+)?\\b)", "g");
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  document.querySelectorAll("pre > code").forEach(function (el) {
    if (el.closest(".sem-cor") || el.closest("pre.prompt")) return;
    var src = el.textContent, out = "", ult = 0, m;
    re.lastIndex = 0;
    while ((m = re.exec(src))) {
      if (!m[0]) { re.lastIndex++; continue; }
      out += esc(src.slice(ult, m.index));
      var cls = m[1] ? "c" : m[2] ? "s" : m[3] ? "k" : m[4] ? "t" : "n";
      out += '<span class="' + cls + '">' + esc(m[0]) + "</span>";
      ult = re.lastIndex;
    }
    el.innerHTML = out + esc(src.slice(ult));
  });
})();
