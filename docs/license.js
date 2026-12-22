// Fills the year and the name into the license on the page, and copies or saves the result.
const $ = (id) => document.getElementById(id);
const text = $("license"), year = $("year"), holder = $("holder"), said = $("said");
const blank = { year: text.querySelector(".year").textContent, holder: text.querySelector(".holder").textContent };
year.value = new Date().getFullYear();
const fill = () => {
  text.querySelector(".year").textContent = year.value.trim() || blank.year;
  text.querySelector(".holder").textContent = holder.value.trim() || blank.holder;
};
const missing = () => {
  if (year.value.trim() && holder.value.trim()) return false;
  (year.value.trim() ? holder : year).focus();
  said.textContent = said.dataset.missing;
  return true;
};
year.oninput = holder.oninput = () => { fill(); said.textContent = ""; };
$("copy").onclick = async () => {
  if (missing()) return;
  try {
    await navigator.clipboard.writeText(text.textContent);
    said.textContent = said.dataset.copied;
  } catch {
    getSelection().selectAllChildren(text);
    said.textContent = said.dataset.select;
  }
};
$("save").onclick = (e) => {
  if (missing()) return e.preventDefault();
  const url = URL.createObjectURL(new Blob([text.textContent], { type: "application/octet-stream" }));
  e.currentTarget.href = url;
  setTimeout(() => URL.revokeObjectURL(url), 10000);
};
fill();
