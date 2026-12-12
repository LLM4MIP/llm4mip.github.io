(() => {
  "use strict";
  const dialog = document.querySelector("dialog");
  const preview = dialog.querySelector("pre");
  const download = dialog.querySelector("#file-download");

  document.querySelector(".reader").addEventListener("click", async event => {
    const link = event.target.closest("a[data-preview]");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (link.origin !== location.origin || location.protocol === "file:" || !dialog.showModal) return;
    event.preventDefault();
    const request = new AbortController();
    dialog.addEventListener("close", () => request.abort(), {once: true});
    dialog.querySelector("#file-title").textContent = link.pathname.split("/").pop();
    download.href = link.href;
    preview.textContent = "Loading…";
    dialog.showModal();
    preview.scrollTo(0, 0);
    try {
      const result = await fetch(link.href, {signal: request.signal, mode: "same-origin"});
      if (!result.ok) throw new Error(String(result.status));
      const text = await result.text();
      if (!request.signal.aborted) preview.textContent = text;
    } catch (error) {
      if (!request.signal.aborted) preview.textContent = "Preview unavailable. Use Download to open the file.";
    }
  });
})();
