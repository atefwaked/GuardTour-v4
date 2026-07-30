document.addEventListener("DOMContentLoaded", () => {

    const mapDiv = document.getElementById("map");

    if (!mapDiv) return;

    const map = L.map("map");

    map.setView([30.0444, 31.2357], 11);

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            maxZoom: 19,
            attribution: "© OpenStreetMap"
        }
    ).addTo(map);

    // Cairo Marker (Temporary)
    L.marker([30.0444, 31.2357])
        .addTo(map)
        .bindPopup("GuardTour HQ");

    // Force Leaflet to recalculate size
    setTimeout(() => {
        map.invalidateSize();
    }, 300);

});