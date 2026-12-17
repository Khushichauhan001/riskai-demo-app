const input = document.getElementById("search")
const preview = document.getElementById("preview")

input.addEventListener("input", () => {
  preview.innerHTML = "Results for " + input.value
})
