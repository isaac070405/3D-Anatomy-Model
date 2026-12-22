// Traditional Chinese (繁體中文) language pack. Scripts load in this order: names first (registers with lang/loader.js, which defines window.__zh), then interface text.
(function () {
  const base = document.currentScript.src.replace(/index\.js(\?.*)?$/, '');
  window.__langFiles(base, ['names.js', 'ui.js']);
})();
