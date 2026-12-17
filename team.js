// Жалпыға ашық GitHub деректері. Токен қажет емес.
const repository = "Kaipnazar3523/git-lab-6-10";
const refresh = document.getElementById("refresh");
const info = document.getElementById("info");
refresh.hidden = false;

async function verifyAuthor(card) {
  const login = card.dataset.login;
  const url = new URL("https://api.github.com/repos/" + repository + "/commits");
  url.search = new URLSearchParams({ sha: "master", author: login, per_page: 5 });
  const response = await fetch(url, {cache: "no-store", credentials: "omit"});
  if (!response.ok) throw new Error(String(response.status));
  const rows = await response.json();
  const commits = rows.filter(row => row.author?.login === login && row.parents.length < 2);
  const record = card.querySelector(".history");
  if (!commits.length) {
    if (rows.length === 0) record.textContent = "master тармағында осы аккаунтқа тіркелген коммит табылмады.";
    return;
  }
  const items = commits.slice(0, 2).map(row => {
    const link = document.createElement("a");
    link.href = "https://github.com/" + repository + "/commit/" + row.sha;
    link.textContent = row.sha.slice(0, 7) + " · " + row.commit.message.split("\n")[0];
    return link;
  });
  record.replaceChildren(...items);
}

refresh.addEventListener("click", async () => {
  refresh.disabled = true;
  info.textContent = "GitHub тарихы тексеріліп жатыр…";
  const checks = await Promise.allSettled(
    Array.from(document.querySelectorAll("[data-login]"), verifyAuthor)
  );
  const failed = checks.filter(item => item.status === "rejected").length;
  info.textContent = failed
    ? "Кейбір аккаунттар жаңартылмады. Сақталған деректер мен GitHub сілтемелерін пайдаланыңыз."
    : "Тексерілді. master тармағындағы соңғы авторлық коммиттер көрсетілді. Кодтың өзгерген жолдарын көру үшін коммитті ашыңыз.";
  refresh.disabled = false;
});
