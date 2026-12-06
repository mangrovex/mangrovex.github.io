/* Muestra la palabra "mangrovex" con la tipografía del logotipo en todo el sitio.
   La fuente (assets/fonts/mangrovex-brand.woff2) solo contiene esas nueve letras;
   se genera con scripts/build_brand_font.py. */
(function () {
  var css = "@font-face{font-family:'mangrovex brand';src:url('/assets/fonts/mangrovex-brand.woff2?v=20261206') format('woff2');font-weight:100 900;font-display:swap}" +
    ".mgx{font-family:'mangrovex brand',sans-serif;font-weight:700;font-style:normal;letter-spacing:0;text-transform:none;white-space:nowrap}" +
    ".mgx-x{color:#14A9B8}";
  var style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  // Palabra suelta: no toca direcciones como mangrovex.github.io, github.com/mangrovex o correos.
  var WORD = /(^|[^\w@.\/-])(mangrove)(x)(?![\w@\/-]|\.\w)/gi;
  var SKIP = /^(SCRIPT|STYLE|TEXTAREA|INPUT|SELECT|OPTION|TITLE|CODE|PRE|SVG|NOSCRIPT)$/;

  function wrap(node) {
    var text = node.nodeValue;
    WORD.lastIndex = 0;
    if (!WORD.test(text)) return;
    WORD.lastIndex = 0;
    var frag = document.createDocumentFragment(), last = 0, m;
    while ((m = WORD.exec(text))) {
      var start = m.index + m[1].length;
      frag.appendChild(document.createTextNode(text.slice(last, start)));
      var span = document.createElement("span");
      span.className = "mgx";
      span.appendChild(document.createTextNode(m[2].toLowerCase()));
      var x = document.createElement("span");
      x.className = "mgx-x";
      x.textContent = "x";
      span.appendChild(x);
      frag.appendChild(span);
      last = start + m[2].length + 1;
    }
    frag.appendChild(document.createTextNode(text.slice(last)));
    node.parentNode.replaceChild(frag, node);
  }

  function scan(rootNode) {
    var walker = document.createTreeWalker(rootNode, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        for (var p = n.parentNode; p && p !== rootNode.parentNode; p = p.parentNode) {
          if (p.nodeType === 1 && (SKIP.test(p.nodeName) || p.classList.contains("mgx") || p.isContentEditable)) return NodeFilter.FILTER_REJECT;
        }
        return /mangrovex/i.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    var found = [];
    while (walker.nextNode()) found.push(walker.currentNode);
    found.forEach(wrap);
  }

  function start() {
    scan(document.body);
    // Contenido que se dibuja después (por ejemplo, el catálogo de proyectos).
    new MutationObserver(function (records) {
      records.forEach(function (r) {
        r.addedNodes.forEach(function (n) {
          if (n.nodeType === 3 && n.parentNode) scan(n.parentNode);
          else if (n.nodeType === 1 && !n.classList.contains("mgx")) scan(n);
        });
      });
    }).observe(document.body, { childList: true, subtree: true });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
