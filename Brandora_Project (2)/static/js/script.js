// Brandora frontend interactions
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".flash").forEach((message) => {
    window.setTimeout(() => message.classList.add("fade-out"), 4500);
  });
});
