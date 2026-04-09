const form = document.getElementById("task-form");
const instructionInput = document.getElementById("instruction");
const executionSelect = document.getElementById("execution_mode");
const resultBox = document.getElementById("task-result");
const stateOutput = document.getElementById("world-state");
const refreshButton = document.getElementById("refresh-state");

async function fetchWorldState() {
  try {
    const response = await fetch("/world-state");
    if (!response.ok) {
      throw new Error(`Failed to load world state: ${response.status}`);
    }
    const state = await response.json();
    stateOutput.textContent = JSON.stringify(state, null, 2);
  } catch (error) {
    stateOutput.textContent = `Error: ${error.message}`;
  }
}

async function runTask(event) {
  event.preventDefault();
  const payload = {
    instruction: instructionInput.value.trim(),
    execution_mode: executionSelect.value,
  };

  if (!payload.instruction) {
    resultBox.textContent = "Please enter a task instruction.";
    resultBox.classList.remove("hidden");
    return;
  }

  resultBox.textContent = "Running task...";
  resultBox.classList.remove("hidden");

  try {
    const response = await fetch("/tasks/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      throw new Error(`Request failed: ${response.status} ${response.statusText}`);
    }

    const result = await response.json();
    resultBox.textContent = JSON.stringify(result, null, 2);
    instructionInput.value = "";
    await fetchWorldState();
  } catch (error) {
    resultBox.textContent = `Error: ${error.message}`;
  }
}

form.addEventListener("submit", runTask);
refreshButton.addEventListener("click", fetchWorldState);
window.addEventListener("load", fetchWorldState);
