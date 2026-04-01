import { setActiveNav } from "./ui.js";
import { getUser } from "./auth.js";

function renderAuthLinks(isPages) {
  const mount = document.getElementById("authLinks");
  if (!mount) return;

  const user = getUser();
  document.querySelectorAll("[data-private]").forEach((n) => {
    n.style.display = user ? "" : "none";
  });

  const href = (p) => (isPages ? `./${p}` : `./pages/${p}`);

  if (!user) {
    mount.innerHTML = `
      <a class="link" data-nav href="${href("login.html")}">Login</a>
      <a class="link" data-nav href="${href("register.html")}">Register</a>
    `;
    return;
  }

  mount.innerHTML = `
    <span class="pill mono">${user.username || user.email}</span>
    <a class="link" href="#" id="logoutLink">Logout</a>
  `;

  const logout = document.getElementById("logoutLink");
  if (logout) {
    logout.addEventListener("click", (e) => {
      e.preventDefault();
      localStorage.removeItem("user");
      location.href = isPages ? "./login.html" : "./pages/login.html";
    });
  }
}

async function loadNav() {
  const mount = document.querySelector("[data-nav-mount]");
  if (!mount) return;

  // Resolve relative path: pages/* needs ../_shared_nav.html, root needs ./_shared_nav.html
  const isPages = location.pathname.includes("/pages/");
  const navPath = isPages ? "../_shared_nav.html" : "./_shared_nav.html";
  const html = await fetch(navPath).then((r) => r.text());
  mount.innerHTML = html;
  renderAuthLinks(isPages);
  setActiveNav();
}

loadNav();

