(() => {
     // ↓likeForms.forEach() の代わりに、document に submit イベントを登録するように変更
    const likeForms = document.querySelectorAll(".post-like");

    document.addEventListener("submit", async (event) => {
        form.addEventListener("submit", async (event) => {
            // 送信されたのがいいねのフォームかどうかを確認する部分を追加
            const form = event.target.closest(".post-like");
            if (!form) {
                return;
            }

            // フォームの通常の送信（ページの移動）を止める
            event.preventDefault();

            const button = form.querySelector(".like-button");
            const count = form.querySelector(".like-count");

            button.disabled = true; // 通信中はボタンを押せないようにする。連打対策

            try {
                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: {
                        "X-Requested-With": "XMLHttpRequest",
                    },
                });

                // サーバーからの返事が失敗だったときにエラーを起こす部分を追加
                if (!response.ok) {
                    throw new Error(`いいねに失敗しました（${response.status}）`);
                }

                const data = await response.json();

                // サーバーから返ってきた結果を画面に反映する
                button.classList.toggle("is-liked", data.is_liked);
                if (data.is_liked) {
                    button.textContent = "♥";
                } else {
                    button.textContent = "♡";
                }
                count.textContent = data.like_count;
            // 通信に失敗したときの処理（catch）と、最後に必ず実行する処理（finally）
            } catch (error) {
                console.error(error);
                alert("いいねに失敗しました。時間をおいてもう一度お試しください。");
            } finally { // 成功しても失敗しても最後に実行する
                button.disabled = false;
            }
            // ここまで
        });
    });
})();