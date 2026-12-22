(() => {
    const imageAreas = document.querySelectorAll(".post-image-area");

    imageAreas.forEach((imageArea) => {
        imageArea.addEventListener("click", () => {
            imageArea.classList.toggle("is-expanded");
        });
    });
})();