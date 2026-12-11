for (const button of document.querySelectorAll(".copy-code")) {
  button.addEventListener("click", async () => {
    const code = button.closest(".code-block").querySelector("pre code").textContent;
    try {
      await navigator.clipboard.writeText(code);
      button.textContent = "Copied!";
      setTimeout(() => { button.textContent = "Copy code"; }, 1800);
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(button.closest(".code-block").querySelector("pre code"));
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Select & copy";
    }
  });
}
const headingLinks = [...document.querySelectorAll('.sidebar nav a[href^="#"]')];
const headings = headingLinks.map(link => document.getElementById(link.hash.slice(1))).filter(Boolean);
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        for (const link of headingLinks) {
          const active = link.hash === "#" + entry.target.id;
          link.classList.toggle("active", active);
          if (active) link.setAttribute("aria-current", "location");
          else link.removeAttribute("aria-current");
        }
      }
    }
  }, { rootMargin: "-5% 0px -65% 0px" });
  headings.forEach(heading => observer.observe(heading));
}
