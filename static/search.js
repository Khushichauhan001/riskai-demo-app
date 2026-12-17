const input = document.getElementById("search")
const preview = document.getElementById("preview")

input.addEventListener("input", () => {
  preview.textContent = `Results for ${input.value}`
})
