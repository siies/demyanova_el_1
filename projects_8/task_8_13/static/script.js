const result = document.getElementById("result");
let lastRequest = 0;
let imageUrl = "";

function show(content) {
    if (imageUrl) {
        URL.revokeObjectURL(imageUrl);
        imageUrl = "";
    }
    result.innerHTML = content;
}

document.querySelectorAll("button[data-url]").forEach((button) => {
    button.addEventListener("click", async () => {
        const request = ++lastRequest;
        show("<p>Загрузка...</p>");

        try {
            const response = await fetch(button.dataset.url);
            const type = response.headers.get("content-type") || "";
            if (!response.ok) {
                const data = type.includes("application/json") ? await response.json() : {};
                throw new Error(data.error || `Ошибка сервера (${response.status}). Проверьте терминал Flask.`);
            }

            if (button.dataset.type === "image") {
                if (!type.startsWith("image/")) throw new Error("Сервер не вернул график.");
                const image = await response.blob();
                if (request !== lastRequest) return;
                imageUrl = URL.createObjectURL(image);
                result.innerHTML = `<img src="${imageUrl}" alt="${button.textContent}">`;
            } else {
                if (!type.includes("application/json")) throw new Error("Сервер не вернул данные для показателя.");
                const data = await response.json();
                if (request !== lastRequest) return;
                result.innerHTML = `<h2>${data.label}</h2><p>${data.value}</p>`;
            }
        } catch (error) {
            if (request !== lastRequest) return;
            show('<p class="error"></p>');
            result.querySelector(".error").textContent = error.message || "Ошибка загрузки.";
        }
    });
});

document.getElementById("clear").addEventListener("click", () => {
    lastRequest++;
    show("<p>Выберите показатель или график.</p>");
});
