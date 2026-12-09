// Filtre les livres déjà présents dans la page (le HTML est produit par build.py).
const q = document.getElementById("q");
const btn = document.getElementById("sbtn");
btn.addEventListener("click", () => {
  q.classList.toggle("on");
  if (q.classList.contains("on")) q.focus();
});
q.addEventListener("input", () => {
  const t = q.value.trim().toLowerCase();
  let visibles = 0;
  document.querySelectorAll(".book").forEach(b => {
    const ok = !t || b.dataset.recherche.includes(t);
    b.hidden = !ok;
    if (ok) visibles++;
  });
  const vide = document.getElementById("vide");
  if (vide) vide.hidden = visibles > 0;
});
