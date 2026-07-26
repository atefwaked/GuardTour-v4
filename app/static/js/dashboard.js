document.addEventListener("DOMContentLoaded", () => {

    const mapDiv = document.getElementById("map");

    if(!mapDiv) return;

    const map = L.map("map").setView([30.0444,31.2357],11);

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            attribution:"© OpenStreetMap"
        }
    ).addTo(map);

});
