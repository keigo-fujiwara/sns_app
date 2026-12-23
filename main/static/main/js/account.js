(() => {
    const sortTabs = document.querySelectorAll(".sort-tab");

    sortTabs.forEach((tab) => {
        tab.addEventListener("click", () => {
            // data-sort 属性の値（new / popular / old）を取り出す
            const sort = tab.dataset.sort;
            // ?sort=〇〇 を付けた URL に移動する
            window.location.href = `?sort=${sort}`;
        });
    });
})();