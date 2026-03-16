document.getElementById("policyForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const data = {
    customer_name: document.getElementById("name").value,
    age: parseInt(document.getElementById("age").value),
    vehicle: document.getElementById("vehicle").value,
    location: document.getElementById("location").value
  };

  try {
    const response = await fetch("/create-policy", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    const result = await response.json();

    const resultContainer = document.getElementById("resultContainer");
    const resultText = document.getElementById("result");

    if (result.policy_status === "APPROVED") {
      resultText.innerHTML = `<span class="text-success fw-bold">Policy APPROVED ✅</span><br>
      Customer: ${result.customer_name}<br>
      Risk Level: ${result.risk_level}<br>
      Risk Score: ${result.risk_score}<br>
      Policy ID: ${result.policy_id}`;
    } else {
      resultText.innerHTML = `<span class="text-danger fw-bold">Policy REJECTED ❌</span><br>
      Customer: ${result.customer_name}<br>
      Risk Level: ${result.risk_level}<br>
      Risk Score: ${result.risk_score}<br>
      Policy ID: ${result.policy_id}`;
    }

    resultContainer.style.display = "block";

  } catch (err) {
    console.error(err);
    const resultContainer = document.getElementById("resultContainer");
    const resultText = document.getElementById("result");
    resultText.innerHTML = `<span class="text-danger fw-bold">Error connecting to the service.</span>`;
    resultContainer.style.display = "block";
  }
});