// Copy buttons. The page works without this file; the commands are plain text.
document.querySelectorAll("button.copy").forEach((button) => {
  const label = button.querySelector("span");
  button.addEventListener("click", async () => {
    const text = button.dataset.copy;
    try {
      await navigator.clipboard.writeText(text);
    } catch (_err) {
      // Older browsers or a denied permission: select the command so it can be copied by hand.
      const code = button.parentElement.querySelector("code");
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      return;
    }
    button.classList.add("is-done");
    label.textContent = "Copied";
    setTimeout(() => {
      button.classList.remove("is-done");
      label.textContent = "Copy";
    }, 1500);
  });
});
