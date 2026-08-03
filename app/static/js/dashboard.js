document.addEventListener("DOMContentLoaded", async () => {

    const mapDiv = document.getElementById("map");
    if (!mapDiv) return;

    const map = L.map("map").setView([30.0444, 31.2357], 14);

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            maxZoom: 19,
            attribution: "© OpenStreetMap"
        }
    ).addTo(map);

    setTimeout(() => map.invalidateSize(), 300);

    try {

        const response = await fetch("/api/live/dashboard");
        const data = await response.json();

        const bounds = [];

        // Checkpoints
        data.checkpoints.forEach(cp => {

            if (!cp.latitude || !cp.longitude) return;

            L.circleMarker(
                [cp.latitude, cp.longitude],
                {
                    radius: 7,
                    color: "#0d6efd",
                    fillColor: "#0d6efd",
                    fillOpacity: 0.9
                }
            )
            .addTo(map)
            .bindPopup(cp.name);

            bounds.push([cp.latitude, cp.longitude]);
        });

        // Devices
        data.devices.forEach(device => {

            if (!device.latitude || !device.longitude) return;

            L.marker([device.latitude, device.longitude])
                .addTo(map)
                .bindPopup(
                    `<b>${device.guard ?? "Unknown Guard"}</b><br>
                     Battery: ${device.battery ?? "-"}%`
                );

            bounds.push([device.latitude, device.longitude]);
        });

        // Patrol Routes
        data.patrols.forEach(patrol => {

            const points = patrol.logs
                .filter(log => log.latitude && log.longitude)
                .map(log => [log.latitude, log.longitude]);

            if (points.length > 1) {
                L.polyline(points, {
                    color: "#198754",
                    weight: 4
                }).addTo(map);
            }
        });

        if (bounds.length) {
            map.fitBounds(bounds, { padding: [40, 40] });
        }

    } catch (err) {
        console.error("Live dashboard error:", err);
    }

});
function updateMapTime() {

    const el = document.getElementById("mapLastUpdate");

    if (!el) return;

    const now = new Date();

    el.innerHTML =
        '<i class="fa-solid fa-clock me-1"></i>' +
        now.toLocaleTimeString();

}

updateMapTime();

setInterval(updateMapTime,1000);

function toggleMapFullscreen() {

    const map = document.getElementById("map");

    if (!document.fullscreenElement) {

        map.requestFullscreen();

    } else {

        document.exitFullscreen();

    }

}
function updateClock(){

    const now=new Date();

    document.getElementById("clock").innerHTML=

        now.toLocaleTimeString();

}

updateClock();

setInterval(updateClock,1000);