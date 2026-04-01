export function setActiveNav() {
  const path = location.pathname.split("/").pop() || "index.html";
  const links = document.querySelectorAll("[data-nav]");
  links.forEach((a) => {
    const target = a.getAttribute("href") || "";
    const current = target.endsWith(path);
    if (current) a.setAttribute("aria-current", "page");
    else a.removeAttribute("aria-current");
  });
}

export function el(id) {
  return document.getElementById(id);
}

export function formatHash(hash) {
  if (!hash) return "";
  const s = String(hash);
  if (s.length <= 18) return s;
  return `${s.slice(0, 10)}…${s.slice(-8)}`;
}

export function showNotice(targetEl, kind, text) {
  if (!targetEl) return;
  targetEl.className = `notice ${kind === "ok" ? "ok" : "err"}`;
  targetEl.textContent = text;
  targetEl.hidden = false;
}

