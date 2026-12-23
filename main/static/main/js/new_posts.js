(() => {
    const newPostsButton = document.querySelector("#new-posts-button");

    // サーバーに新しい投稿の件数を問い合わせ、あればボタンを表示する関数
    const checkNewPosts = async () => {
        try {
            const response = await fetch(newPostsButton.dataset.url);
            if (!response.ok) {
                throw new Error("新しい投稿の件数を取得できませんでした");
            }
            const data = await response.json();
            if (data.count > 0) {
                newPostsButton.textContent = `新しい投稿が ${data.count} 件あります`;
                newPostsButton.hidden = false;
            }
        } catch (error) {
            console.error(error);
        }
    };

    // 30 秒ごとに問い合わせる
    setInterval(checkNewPosts, 30 * 1000);

    // ボタンを押したら、ページを再読み込みする
    newPostsButton.addEventListener("click", () => {
        window.location.reload();
    });
})();