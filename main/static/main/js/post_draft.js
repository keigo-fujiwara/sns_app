(() => {
    const textInput = document.querySelector("#text");
    const form = textInput.form;

    // 入力欄が空のときだけ、保存しておいた下書きを入力欄に戻す
    const draft = localStorage.getItem("post-draft");
    if (draft !== null && textInput.value === "") {
        textInput.value = draft;
    }

    // 入力するたびに、下書きとして保存する
    textInput.addEventListener("input", () => {
        localStorage.setItem("post-draft", textInput.value);
    });

    // 投稿するときは、下書きを削除する
    form.addEventListener("submit", () => {
        localStorage.removeItem("post-draft");
    });
})();