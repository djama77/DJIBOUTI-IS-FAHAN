const fileInput = document.getElementById("audio-file");
const fileName = document.getElementById("file-name");
const button = document.getElementById("transcribe");
const result = document.getElementById("result");

fileInput.addEventListener("change", () => {
  const file = fileInput.files && fileInput.files[0];
  fileName.textContent = file ? file.name : "Aucun fichier sélectionné";
  result.hidden = true;
});

button.addEventListener("click", async () => {
  const file = fileInput.files && fileInput.files[0];
  if (!file) return showMessage("Sélectionnez d'abord un fichier audio.", true);
  if (file.size > 20 * 1024 * 1024) return showMessage("Le fichier dépasse la limite de 20 Mo.", true);

  button.disabled = true;
  button.textContent = "Transcription en cours…";
  try {
    const language = document.getElementById("language").value;
    const body = new FormData();
    body.append("audio", file);
    const url = "http://127.0.0.1:8000/api/v1/transcriptions?language=" + encodeURIComponent(language);
    const response = await fetch(url, {method: "POST", body});
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "La demande a échoué.");
    showTranscription(data);
  } catch (error) {
    showMessage(error.message || "API inaccessible. Vérifiez que le serveur backend est démarré.", true);
  } finally {
    button.disabled = false;
    button.textContent = "Vérifier et envoyer l'audio →";
  }
});

function showMessage(message, isError) {
  result.textContent = message;
  result.className = isError ? "result error" : "result";
  result.hidden = false;
}

function showTranscription(data) {
  result.replaceChildren();
  const heading = document.createElement("strong");
  heading.textContent = "Transcription";
  const transcript = document.createElement("p");
  transcript.className = "transcript-text";
  transcript.textContent = data.text || "(Aucun texte reconnu.)";
  const meta = document.createElement("small");
  const probability = typeof data.language_probability === "number"
    ? " · probabilité de langue : " + Math.round(data.language_probability * 100) + "%"
    : "";
  meta.textContent = "Moteur : " + data.provider + probability;
  result.append(heading, transcript, meta);
  result.className = "result";
  result.hidden = false;
}
