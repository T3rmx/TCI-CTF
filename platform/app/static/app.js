const form = document.getElementById("submit-form");
const input = document.getElementById("flag-input");
const resultEl = document.getElementById("result");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const flag = input.value.trim();
  if (!flag) return;
  resultEl.className = "result";
  resultEl.textContent = "Checking\u2026";
  try {
    const res = await fetch("/api/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ challenge_id: window.CHALLENGE_ID, flag }),
    });
    const data = await res.json();
    const ok = data.result === "Correct";
    resultEl.classList.add(ok ? "correct" : "wrong");
    resultEl.textContent = data.result;
    if (ok) {
      input.disabled = true;
      form.querySelector("button").disabled = true;
    }
  } catch (err) {
    resultEl.classList.add("wrong");
    resultEl.textContent = "Error";
  }
});
