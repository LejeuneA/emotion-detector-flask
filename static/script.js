async function runEmotionAnalysis() {
    const input = document.getElementById("textToAnalyze");
    const output = document.getElementById("system_response");
    const button = document.getElementById("analyzeButton");

    output.textContent = "Analyzing…";
    button.disabled = true;
    try {
        const response = await fetch(
            `/emotionDetector?textToAnalyze=${encodeURIComponent(input.value)}`
        );
        output.textContent = await response.text();
        output.classList.toggle("error", output.textContent.startsWith("Invalid"));
    } catch (error) {
        output.textContent = "The analysis service is unavailable. Please try again.";
        output.classList.add("error");
    } finally {
        button.disabled = false;
    }
}

const demoText = new URLSearchParams(window.location.search);
if (demoText.has("text")) {
    document.getElementById("textToAnalyze").value = demoText.get("text");
    runEmotionAnalysis();
}
