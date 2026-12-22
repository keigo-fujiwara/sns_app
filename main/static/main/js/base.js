(() => {
    const settingsButton = document.querySelector("#settings-button");
    const settingsMenu = document.querySelector("#settings-menu");

    // 設定ボタンを押すたびに、メニューの表示・非表示を切り替える
    settingsButton.addEventListener("click", () => {
        settingsMenu.hidden = !settingsMenu.hidden;
    });

    // ここからメニューを閉じる 2 つの処理を追加
    // メニューとボタン以外の場所をクリックしたら、メニューを閉じる
    document.addEventListener("click", (event) => {
        const clickedMenu = settingsMenu.contains(event.target);
        const clickedButton = settingsButton.contains(event.target);
        if (!clickedMenu && !clickedButton) {
            settingsMenu.hidden = true;
        }
    });

    // Esc キーを押したら、メニューを閉じる
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            settingsMenu.hidden = true;
        }
    });

    // ここからダークモードを切り替える処理を追加
    const themeToggle = document.querySelector("#theme-toggle");

    // ダークモードの ON・OFF を画面に反映する関数
    const applyTheme = (isDark) => {
        document.documentElement.classList.toggle("dark-mode", isDark);
        themeToggle.checked = isDark; // 新しく追加
    };

    // ↓ページを開いたときに、保存しておいた設定を反映する処理を追加
    applyTheme(localStorage.getItem("theme") === "dark");

    // チェックボックスが切り替わったら、画面に反映する
    themeToggle.addEventListener("change", () => {
        applyTheme(themeToggle.checked);
        // ここから設定を保存する処理を追加
        if (themeToggle.checked) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
        // ここまで
    });
})();
