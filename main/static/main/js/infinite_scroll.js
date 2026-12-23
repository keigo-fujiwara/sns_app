(() => {
    const postList = document.querySelector("#post-list");
    let isLoading = false; // 読み込み中かどうか
    let hasMore = true; // まだ読み込んでいない投稿があるかどうか

    // 続きの投稿を読み込んで、一覧の最後に追加する関数
    const loadMorePosts = async () => {
        isLoading = true;
        try {
            // すでに表示している投稿の数を、次に読み込む位置にする
            const offset = postList.querySelectorAll(".post-card").length;
            const response = await fetch(`${postList.dataset.url}?offset=${offset}`);
            if (!response.ok) {
                throw new Error(`投稿の読み込みに失敗しました（${response.status}）`);
            }
            const data = await response.json();
            postList.insertAdjacentHTML("beforeend", data.html);
            hasMore = data.has_more;
        } catch (error) {
            console.error(error);
        } finally {
            isLoading = false;
        }
    };

    window.addEventListener("scroll", () => {
        // 読み込み中か、もう読み込む投稿がなければ何もしない
        if (isLoading || !hasMore) {
            return;
        }
        // ページの一番下まで、あと 200px 以内になったら読み込む
        if (window.scrollY + window.innerHeight >= document.body.scrollHeight - 200) {
            loadMorePosts();
        }
    });
})();