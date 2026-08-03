document.addEventListener("DOMContentLoaded", () => {

    const menuToggle = document.getElementById("menuToggle");
    const sidebar = document.querySelector(".sidebar");
    const wrapper = document.querySelector(".main-wrapper");

    if (!menuToggle || !sidebar || !wrapper) return;

    menuToggle.addEventListener("click", () => {

        if (window.innerWidth <= 768) {

            sidebar.classList.toggle("show");
            return;

        }

        sidebar.classList.toggle("collapsed");
        wrapper.classList.toggle("expanded");

    });

});