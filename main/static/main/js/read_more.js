(() => {
    const captions = document.querySelectorAll(".post-caption");

    captions.forEach((caption) => {
        // まずは 2 行で切った状態にする
        caption.classList.add("is-collapsed");

        // 2 行に収まっている場合は、ボタンを付けずに元に戻す
        if (caption.scrollHeight <= caption.clientHeight) {
            caption.classList.remove("is-collapsed");
            return;
        }

        // 「続きを見る」ボタンを作り、投稿文のすぐ後ろに追加する
        const button = document.createElement("button");
        button.type = "button";
        button.classList.add("read-more-button");
        button.textContent = "続きを見る";
        caption.after(button);

        // ボタンが押されたら全文を表示し、ボタンを消す
        button.addEventListener("click", () => {
            caption.classList.remove("is-collapsed");
            button.remove();
        });
    });
})();