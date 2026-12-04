(function () {
  "use strict";

  // Confirmações explícitas exigidas pelo RNF06. O processamento do negócio fica no Flask.
  document.addEventListener("submit", function (event) {
    const form = event.target;
    if (!(form instanceof HTMLFormElement)) return;
    const message = form.dataset.confirm;
    if (message && !window.confirm(message)) {
      event.preventDefault();
    }
  });
})();
