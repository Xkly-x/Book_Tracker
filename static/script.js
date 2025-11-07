document.addEventListener('DOMContentLoaded', () => {
    // Прогресс-бары
    const pdata = document.getElementById('progress-data');
    if (pdata) {
        const total = parseInt(pdata.dataset.total) || 0;
        const finished = parseInt(pdata.dataset.finished) || 0;
        const reading = parseInt(pdata.dataset.reading) || 0;
        const planned = parseInt(pdata.dataset.planned) || 0;

        const setBar = (id, count) => {
            const el = document.getElementById(id);
            if (!el) return;
            const percent = total ? Math.round((count / total) * 100) : 0;
            el.style.width = percent + '%';
            el.textContent = percent + '%';
        };
        setBar('finished-bar', finished);
        setBar('reading-bar', reading);
        setBar('planned-bar', planned);
    }

    // Удаление книг с подтверждением
    document.querySelectorAll('.delete-book').forEach(btn => {
        btn.addEventListener('click', e => {
            e.preventDefault();
            const url = btn.dataset.url;
            if (confirm('Удалить эту книгу?')) {
                fetch(url, {method: 'POST', headers: {'X-CSRFToken': getCookie('csrftoken')}})
                    .then(() => location.reload());
            }
        });
    });

    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let cookie of cookies) {
                cookie = cookie.trim();
                if (cookie.startsWith(name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
});
// Удаление целей
document.querySelectorAll('.delete-goal').forEach(btn => {
    btn.addEventListener('click', e => {
        e.preventDefault();
        const url = btn.dataset.url;
        if (confirm('Удалить эту цель?')) {
            fetch(url, {
                method: 'POST',
                headers: {'X-CSRFToken': getCookie('csrftoken')}
            }).then(() => location.reload());
        }
    });
});
