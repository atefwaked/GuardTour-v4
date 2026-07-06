document.addEventListener("DOMContentLoaded", function () {

    new DataTable("#guardsTable", {

        pageLength: 10,

        responsive: true,

        language: {

            search: "Search:",

            lengthMenu: "Show _MENU_",

            info: "Showing _START_ to _END_ of _TOTAL_",

            paginate: {

                first: "First",

                last: "Last",

                next: "Next",

                previous: "Prev"

            }

        }

    });

});
