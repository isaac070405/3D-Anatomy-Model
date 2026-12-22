// Latin (Latina) language pack. Scripts load in this order: the Latin name builder (shared with the latin add-on), then names.js (defines window.__zh).
(function () {
  const base = document.currentScript.src.replace(/index\.js(\?.*)?$/, '');
  window.__langFiles(base, ['../latin/compose.js', 'names.js']);
})();
