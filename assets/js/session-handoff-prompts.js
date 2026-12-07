"use strict";
for (const button of document.querySelectorAll("[data-copy-prompt]")) {
  button.addEventListener("click", async () => {
    const field = document.getElementById(button.dataset.copyPrompt);
    const status = document.getElementById(field.id.replace(/-text$/, "-status"));
    try { await navigator.clipboard.writeText(field.value); status.textContent = "Prompt copied."; }
    catch (_) { field.closest("details").open = true; field.focus(); field.select(); status.textContent = "Select and copy the full prompt manually."; }
  });
}
