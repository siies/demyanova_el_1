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
            if (!response.ok) {
                const data = await response.json();
                throw new Error(data.error);
            }

            if (button.dataset.type === "image") {
                const image = await response.blob();
                if (request !== lastRequest) return;
                imageUrl = URL.createObjectURL(image);
                result.innerHTML = `<img src="${imageUrl}" alt="${button.textContent}">`;
            } else {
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
