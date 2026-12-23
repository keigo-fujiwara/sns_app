(() => {
    const followForm = document.querySelector("#follow-form");

    // 自分のアカウント画面にはフォローボタンがないので、何もしない
    if (followForm === null) {
        return;
    }

    const followButton = followForm.querySelector("button");
    const followerCount = document.querySelector("#follower-count");

    followForm.addEventListener("submit", async (event) => {
        // フォームの通常の送信（ページの移動）を止める
        event.preventDefault();

        // 通信中はボタンを押せないようにする（連打対策）
        followButton.disabled = true;

        try {
            const response = await fetch(followForm.action, {
                method: "POST",
                body: new FormData(followForm),
                headers: {
                    "X-Requested-With": "XMLHttpRequest",
                },
            });

            if (!response.ok) {
                throw new Error(`フォローに失敗しました（${response.status}）`);
            }

            const data = await response.json();

            // サーバーから返ってきた結果を画面に反映する
            if (data.is_following) {
                followButton.textContent = "フォロー解除";
            } else {
                followButton.textContent = "フォローする";
            }
            followerCount.textContent = data.follower_count;
        } catch (error) {
            console.error(error);
            alert("フォローに失敗しました。時間をおいてもう一度お試しください。");
        } finally {
            followButton.disabled = false;
        }
    });
})();