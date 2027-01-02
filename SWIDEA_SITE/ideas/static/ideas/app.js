async function post(url, data) {
    const response = await fetch(url, {
        method: 'POST',
        headers: { 'X-CSRFToken': document.body.dataset.csrf },
        body: new URLSearchParams(data),
    });
    if (response.redirected) {
        const next = encodeURIComponent(location.pathname + location.search);
        location.href = `${document.body.dataset.loginUrl}?next=${next}`;
        return null;
    }
    if (!response.ok) {
        alert('처리하지 못했습니다. 새로고침 후 다시 시도해주세요.');
        return null;
    }
    return response.json();
}

document.querySelectorAll('.star').forEach((button) => {
    button.addEventListener('click', async () => {
        button.disabled = true;
        const result = await post(button.dataset.url, {});
        if (result) {
            button.setAttribute('aria-pressed', result.starred);
        }
        button.disabled = false;
    });
});

document.querySelectorAll('.interest').forEach((box) => {
    box.querySelectorAll('button').forEach((button) => {
        button.addEventListener('click', async () => {
            button.disabled = true;
            const result = await post(box.dataset.url, { action: button.dataset.action });
            if (result) {
                box.querySelector('.interest-value').textContent = result.interest;
            }
            button.disabled = false;
        });
    });
});
