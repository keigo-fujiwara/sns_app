(() => {
    const MINUTE = 60 * 1000;
    const HOUR = 60 * MINUTE;
    const DAY = 24 * HOUR;

    // 日時を受け取り、「〜分前」のような文字列を返す関数
    // （「7 日以上前の場合は null を返す」のコメントは削除）
    const formatRelativeTime = (date) => {
        const diff = Date.now() - date.getTime();

        if (diff < MINUTE) {
            return "たった今";
        }
        if (diff < HOUR) {
            return `${Math.floor(diff / MINUTE)}分前`;
        }

        // ここから変更
        // diff < DAY から return null までを、この部分に書き換える
        const month = date.getMonth() + 1;
        const day = date.getDate();
        const hours = String(date.getHours()).padStart(2, "0");
        const minutes = String(date.getMinutes()).padStart(2, "0");

        // 今日の投稿
        const today = new Date();
        if (date.toDateString() === today.toDateString()) {
            return `今日 ${hours}:${minutes}`;
        }

        // 昨日の投稿
        const yesterday = new Date();
        yesterday.setDate(yesterday.getDate() - 1);
        if (date.toDateString() === yesterday.toDateString()) {
            return `昨日 ${hours}:${minutes}`;
        }

        // 今年の投稿
        if (date.getFullYear() === today.getFullYear()) {
            return `${month}月${day}日`;
        }

        // 去年より前の投稿
        return `${date.getFullYear()}年${month}月${day}日`;
        // ここまで
    };

    const updateTimes = () => {
        const times = document.querySelectorAll(".relative-time");
        times.forEach((time) => {
            if (!time.title) {
                time.title = time.textContent.trim();
            }

            const date = new Date(time.dateTime);
            const text = formatRelativeTime(date);
            if (text === null) {
                time.textContent = time.title;
            } else {
                time.textContent = text;
            }
        });
    };

    updateTimes();
    setInterval(updateTimes, MINUTE);
})();

