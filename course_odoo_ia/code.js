if (navigator.clipboard) {
  for (const listing of document.querySelectorAll(".listing")) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "copy";
    button.textContent = "Copiar código";
    button.setAttribute("aria-live", "polite");
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(listing.querySelector("code").textContent);
        button.textContent = "Copiado";
      } catch {
        button.textContent = "Selecciona el código para copiarlo";
      }
    });
    listing.prepend(button);
  }
}
