document.addEventListener("DOMContentLoaded", () => {
  const quizForm = document.getElementById("quiz-form");
  if (!quizForm) return;

  const timerValue = document.getElementById("timer-value");
  const timerBox = document.getElementById("quiz-timer");
  let remaining = Math.max(0, Number.parseInt(quizForm.dataset.remaining || "0", 10));

  const displayTime = () => {
    const minutes = Math.floor(remaining / 60);
    const seconds = remaining % 60;
    timerValue.textContent = String(minutes).padStart(2, "0") + ":" + String(seconds).padStart(2, "0");
    if (remaining <= 60) timerBox.classList.add("urgent");
  };

  const autoSubmit = () => {
    if (quizForm.dataset.submitting === "true") return;
    quizForm.dataset.submitting = "true";
    document.getElementById("time-expired").value = "1";
    timerValue.textContent = "00:00";
    timerBox.classList.add("urgent");
    quizForm.submit();
  };

  displayTime();
  if (remaining <= 0) {
    autoSubmit();
  } else {
    const countdown = window.setInterval(() => {
      remaining -= 1;
      displayTime();
      if (remaining <= 0) {
        window.clearInterval(countdown);
        autoSubmit();
      }
    }, 1000);
  }

  quizForm.addEventListener("submit", (event) => {
    if (quizForm.dataset.submitting === "true") return;
    const unanswered = [...quizForm.querySelectorAll(".panel")].some(
      (panel) => !panel.querySelector('input[type="radio"]:checked')
    );
    if (unanswered) {
      event.preventDefault();
      alert("Please answer every question before submitting.");
      return;
    }
    if (!window.confirm("Are you sure you want to submit your quiz? You cannot change your answers afterward.")) {
      event.preventDefault();
    }
  });
});
