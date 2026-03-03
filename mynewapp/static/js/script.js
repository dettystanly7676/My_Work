const tips = [
  "Always provide fresh water to your pets.",
  "Regular vet checkups keep pets healthy.",
  "Daily exercise is important for pets.",
  "Groom your pet regularly.",
  "Vaccinations protect your pet from diseases."
];

function showTip() {
  const randomTip = tips[Math.floor(Math.random() * tips.length)];
  document.getElementById("tipText").innerText = randomTip;
}

function bookAppointment() {
  const name = document.getElementById("name").value;
  const pet = document.getElementById("pet").value;

  if (name === "" || pet === "") {
    alert("Please fill all fields");
    return;
  }

  document.getElementById("confirmMsg").innerText =
    `Thank you ${name}! Appointment booked for ${pet}.`;
}
