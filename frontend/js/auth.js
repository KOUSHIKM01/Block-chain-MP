export function getUser() {
  try {
    const raw = localStorage.getItem("user");
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export function requireAuth(redirectTo = "./login.html") {
  const user = getUser();
  if (!user) {
    location.href = redirectTo;
    return null;
  }
  return user;
}

