const form = document.getElementById("guardForm");

if (form) {

    form.addEventListener("submit", async function (e) {

        e.preventDefault();

        const formData = new FormData(form);

        const response = await fetch("/guards/create", {

            method: "POST",

            body: formData

        });

        if (response.ok) {

            Swal.fire({

                icon: "success",

                title: "Saved",

                text: "Guard added successfully",

                timer: 1500,

                showConfirmButton: false

            }).then(() => {

                location.reload();

            });

        } else {

            Swal.fire({

                icon: "error",

                title: "Error",

                text: "Unable to save guard"

            });

        }

    });

}