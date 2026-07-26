const notifications = [];

function renderNotifications() {
    const badge = document.getElementById("notification-count");
    const total = document.getElementById("notification-total");
    const list = document.getElementById("notification-list");
    if (!badge || !list) return;

    badge.innerText = notifications.length;

    if (total) {
        total.innerText = notifications.length;
    }
    if (notifications.length === 0) {

        list.innerHTML = `
          <div class="text-center text-muted py-5">

    <i class="fa-regular fa-bell fa-3x mb-3 text-secondary"></i>

    <h6 class="mt-3">No notifications</h6>

    <small>You're all caught up.</small>

</div> 
        `;

        return;
    }

    let html = "";

    notifications.forEach(n => {

        let icon = "fa-circle-info text-primary";

        switch (n.type) {

            case "success":
                icon = "fa-circle-check text-success";
                break;

            case "warning":
                icon = "fa-triangle-exclamation text-warning";
                break;

            case "danger":
                icon = "fa-circle-xmark text-danger";
                break;
        }
        html += `
    <div class="notification-item">

        <div class="d-flex align-items-start">

            <i class="fa-solid ${icon} me-3 mt-1 fs-5"></i>

            <div class="flex-grow-1">

                <div class="fw-semibold">${n.title}</div>

                <div class="small text-muted mb-1">${n.message}</div>

                <small class="text-muted">
                    <i class="fa-regular fa-clock me-1"></i>
                    ${n.time}
                </small>

            </div>

        </div>

    </div>
`;
    });

    list.innerHTML = html;
}
function addNotification(title, message, type = "info") {

    notifications.unshift({
        title,
        message,
        type,
        time: new Date().toLocaleTimeString()
    });

    renderNotifications();
    try {

        new Audio("/static/sounds/notification.mp3").play();

    } catch (e) { }
    const drawer = document.getElementById("notificationDrawer");
    const overlay = document.getElementById("notificationOverlay");

    if (drawer) {
        drawer.classList.add("show");
    }

    if (overlay) {
        overlay.classList.add("show");
    }
}
document.addEventListener("DOMContentLoaded", () => {

    const bell = document.getElementById("notificationBell");
    const drawer = document.getElementById("notificationDrawer");
    const overlay = document.getElementById("notificationOverlay");
    const close = document.getElementById("closeNotificationDrawer");
    const clear = document.getElementById("clearNotifications");

    if (!bell || !drawer) return;

    function openDrawer() {

        drawer.classList.add("show");

        if (overlay)
            overlay.classList.add("show");

    }

    function closeDrawer() {

        drawer.classList.remove("show");

        if (overlay)
            overlay.classList.remove("show");

    }

    bell.addEventListener("click", e => {

        e.preventDefault();

        if (drawer.classList.contains("show"))
            closeDrawer();
        else
            openDrawer();

    });

    if (close)
        close.addEventListener("click", closeDrawer);

    if (overlay)
        overlay.addEventListener("click", closeDrawer);

    if (clear) {

        clear.addEventListener("click", () => {

            notifications.length = 0;

            renderNotifications();

        });

    }

    renderNotifications();

});