
console.log("Linkscout loaded");

document.addEventListener("click", async function (event) {
    const link = event.target.closest("a");

    if (!link || !link.href) return;

    if (!["http:", "https:"].includes(new URL(link.href).protocol)) {
        return;
    }

    event.preventDefault();

    const url = link.href;

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/predict",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url })
            }
        );

        if (!response.ok) {
            throw new Error("Scan failed");
        }

        const data = await response.json();

        if (data.prediction === "Phishing") {
            alert(
                "⚠️ LINKSCOUT WARNING!\n\n" +
                "This link is potentially suspicious.\n\n" +
                url
            );
            return;
        }

        // Legitimate prediction: no warning popup.
        window.location.assign(url);

    } catch (error) {
        alert(
            "Linkscout could not scan this link. " +
            "The link has not been opened."
        );
    }

}, true);
