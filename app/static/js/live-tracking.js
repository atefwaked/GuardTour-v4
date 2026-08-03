
    const map = L.map("map").setView([30.0444, 31.2357], 11);

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            maxZoom: 19,
            attribution: "© OpenStreetMap"
        }
    ).addTo(map);
    const greenIcon = new L.Icon({
        iconUrl: "https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-green.png",
        shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
        iconSize: [25, 41],
        iconAnchor: [12, 41],
        popupAnchor: [1, -34]
    });

    const redIcon = new L.Icon({
        iconUrl: "https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-red.png",
        shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
        iconSize: [25, 41],
        iconAnchor: [12, 41],
        popupAnchor: [1, -34]
    });

    const yellowIcon = new L.Icon({
        iconUrl: "https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-yellow.png",
        shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
        iconSize: [25, 41],
        iconAnchor: [12, 41],
        popupAnchor: [1, -34]
    });

const markers = {};
const animations = {};
const trails = {};
const guardCards = {};
let selectedGuard = null;
let followingDevice = null;
let patrolMap = {};
function followGuard(deviceCode) {

    followingDevice = deviceCode;

    const btn = document.querySelector("#guardDetails button");

    if (btn) {
        btn.innerHTML =
            '<i class="fa-solid fa-location-crosshairs"></i> Following';

        btn.classList.remove("btn-primary");
        btn.classList.add("btn-success");
    }

}

function renderGuardDetails(device) {

    selectedGuard = device;

    const patrol = patrolMap[device.guard_id];

    document.getElementById("guardDetails").innerHTML = `

        <div class="text-center">

            <i class="fa-solid fa-user-shield fa-4x text-primary mb-3"></i>

            <h4>${device.guard_name || device.guard || "Unknown Guard"}</h4>

            <span class="badge ${device.online ? "bg-success" : "bg-danger"}">

                ${device.online ? "Online" : "Offline"}

            </span>

        </div>

        <hr>

        <div class="mb-3">

            <small class="text-muted">Patrol</small>

            <h5>${patrol?.patrol ?? "-"}</h5>

        </div>

        <div class="mb-3">

            <small class="text-muted">Progress</small>

            <div class="progress mt-2">

                <div
                    class="progress-bar bg-success"
                    style="width:${patrol?.progress ?? 0}%">

                    ${patrol?.progress ?? 0}%

                </div>

            </div>

            <small>

                ${patrol?.completed ?? 0}
                /
                ${patrol?.total ?? 0}
                Checkpoints

            </small>

        </div>

        <div class="mb-3">

            <small class="text-muted">Next Checkpoint</small>

            <h6>${patrol?.next_checkpoint ?? "-"}</h6>

        </div>

        <hr>

        <table class="table table-sm">

            <tr>
                <th>Device</th>
                <td>${device.device_code}</td>
            </tr>

            <tr>
                <th>Battery</th>
                <td>${device.battery ?? "-"}%</td>
            </tr>

            <tr>
                <th>Latitude</th>
                <td>${device.latitude ?? "-"}</td>
            </tr>

            <tr>
                <th>Longitude</th>
                <td>${device.longitude ?? "-"}</td>
            </tr>

            <tr>
                <th>Last Seen</th>
                <td>${device.last_seen ?? "-"}</td>
            </tr>

        </table>

        <button
            class="btn btn-primary w-100"
            onclick="followGuard('${device.device_code}')">

            <i class="fa-solid fa-location-crosshairs"></i>

            Follow Guard

        </button>

    `;
}

  let firstLoad = true;
    async function loadLive() {

        try {

            const response = await fetch("/api/live/dashboard");

            const data = await response.json();

            patrolMap = {};

            data.patrols.forEach(p => {
            patrolMap[p.guard_id] = p;
            });

            const total = data.devices.length;
            const online = data.devices.filter(d => d.online).length;

            const offline = total - online;

            const lowBattery = data.devices.filter(d => (d.battery ?? 0) <= 20).length;

            document.getElementById("totalGuards").textContent = total;

            document.getElementById("onlineGuards").textContent = online;
document.getElementById("onlineCountBadge").textContent = online;
            document.getElementById("offlineGuards").textContent = offline;

            document.getElementById("lowBattery").textContent = lowBattery;

            const list = document.getElementById("guardsList");

            if (Object.keys(guardCards).length === 0) {
    list.innerHTML = "";
}
            const bounds = [];
            const keyword = document
                .getElementById("searchGuard")
                .value
                .toLowerCase();
            const activeDevices = new Set();
            data.devices.forEach(device => {

                if (
                    keyword &&
                    !(device.guard ?? "").toLowerCase().includes(keyword) &&
                    !(device.device_code ?? "").toLowerCase().includes(keyword)
                ) {
                    return;
                }
                const statusBadge = device.online
                    ? '<span class="badge bg-success">Online</span>'
                    : '<span class="badge bg-danger">Offline</span>';

                let batteryClass = "bg-success";

                if ((device.battery ?? 0) <= 20)
                    batteryClass = "bg-danger";
                else if ((device.battery ?? 0) <= 50)
                    batteryClass = "bg-warning";

                const lastSeen = device.last_seen
                    ? new Date(device.last_seen).toLocaleString()
                    : "Never";
                let row = guardCards[device.device_code];

if (!row) {

    row = document.createElement("a");

    row.className =
        "list-group-item list-group-item-action";

    guardCards[device.device_code] = row;

    list.appendChild(row);

}
                row.className = "list-group-item list-group-item-action";
const old = row.dataset.hash || "";

const hash =
    `${device.online}-${device.battery}-${device.last_seen}-${device.guard}`;

if (old !== hash) {

    row.dataset.hash = hash;
                row.innerHTML = `
                <div class="d-flex justify-content-between align-items-center">

                    <strong>
                        ${device.guard ?? "Unknown Guard"}
                    </strong>

                    ${statusBadge}

                </div>

                <small class="text-muted">
                    ${device.device_code}
                </small>

                <div class="mt-2">

                    <div class="progress" style="height:8px">

                        <div
                            class="progress-bar ${batteryClass}"
                            style="width:${device.battery ?? 0}%">
                        </div>

                    </div>

                    <small>
                        🔋 ${device.battery ?? 0}%
                    </small>

                    <br>

                    <small class="text-muted">
                        Last Seen:
                        ${lastSeen}
                    </small>

                </div>
            `;
}
               row.onclick = () => {

    document
        .querySelectorAll(".list-group-item")
        .forEach(i => i.classList.remove("active"));

    row.classList.add("active");

    renderGuardDetails(device);

    if (device.latitude != null && device.longitude != null) {

        map.flyTo(
            [device.latitude, device.longitude],
            18,
            {
                duration: 0.8
            }
        );

    }

    markers[device.device_code]?.openPopup();

};

                if (device.latitude == null || device.longitude == null)
                    return;
                bounds.push([
                    device.latitude,
                    device.longitude
                ]);
                activeDevices.add(device.device_code);
                let markerIcon = greenIcon;

                if (!device.online)
                    markerIcon = redIcon;
                else if ((device.battery ?? 100) <= 20)
                    markerIcon = yellowIcon;
                const popup = `
                <b>${device.guard ?? "Unknown Guard"}</b><br>

                Device: ${device.device_code}<br>

                Battery: ${device.battery ?? 0}%<br>

                Status:
                ${device.online ? "🟢 Online" : "🔴 Offline"}<br>

                Last Seen:
                ${lastSeen}
            `;
                // ===== Trail =====

if (!trails[device.device_code]) {
trails[device.device_code] = {
    points: [],
    line: null
};
}
const trail = trails[device.device_code];

const lastPoint =
    trail.points.length > 0
        ? trail.points[trail.points.length - 1]
        : null;

if (
    !lastPoint ||
    lastPoint[0] !== device.latitude ||
    lastPoint[1] !== device.longitude
) {
if (
    typeof device.latitude === "number" &&
    typeof device.longitude === "number" &&
    !isNaN(device.latitude) &&
    !isNaN(device.longitude)
) {

    trail.points.push([
        device.latitude,
        device.longitude
    ]);

    if (trail.points.length > 50) {
        trail.points.shift();
    }
if (trail.points.length >= 2) {

    if (!trail.line) {
        trail.line = L.polyline(trail.points, {
            color: "#0d6efd",
            weight: 4,
            opacity: 0.7
        }).addTo(map);
    } else {
        trail.line.setLatLngs(trail.points);
    }
}
}
}

                if (markers[device.device_code]) {
              const marker = markers[device.device_code];

if (animations[device.device_code]) {
    cancelAnimationFrame(animations[device.device_code]);
}

const start = marker.getLatLng();

const end = L.latLng(
    device.latitude,
    device.longitude
);

const duration = 500;
const startTime = performance.now();
function animate(now) {

    const progress = Math.min(
        (now - startTime) / duration,
        1
    );

    const lat =
        start.lat +
        (end.lat - start.lat) * progress;

    const lng =
        start.lng +
        (end.lng - start.lng) * progress;

    marker.setLatLng([lat, lng]);

    if (progress < 1) {

        animations[device.device_code] =
            requestAnimationFrame(animate);
    }
}
marker
    .setIcon(markerIcon)
    .setPopupContent(popup);

animations[device.device_code] =
    requestAnimationFrame(animate);

marker.off("click");

marker.on("click", () => {

    guardCards[device.device_code]?.click();

});
} else {

    markers[device.device_code] = L.marker(    [
        device.latitude,
        device.longitude
    ],
    {
        icon: markerIcon
    }
)
.addTo(map)
.bindPopup(popup)
.on("click", () => {

    renderGuardDetails(device);

});  
                }
            if (
    followingDevice === device.device_code &&
    device.latitude != null &&
    device.longitude != null
) {
   map.setView(
    [device.latitude, device.longitude],
    map.getZoom(),
    {
        animate: false
    }
); 
}

            });

            for (const code in markers) {

    if (!activeDevices.has(code)) {

        map.removeLayer(markers[code]);
        delete markers[code];
        if (animations[code]) {
    cancelAnimationFrame(animations[code]);
    delete animations[code];
}
       if (guardCards[code]) {

    guardCards[code].remove();

    delete guardCards[code];


} 
if (trails[code]) {

    if (trails[code].line) {
        map.removeLayer(trails[code].line);
    }

    delete trails[code];
}

    }

}
       if (
    firstLoad &&
    data.devices.length > 0 &&
    !selectedGuard
) {

    guardCards[data.devices[0].device_code]?.click();

}
            if (firstLoad) {

                if (bounds.length > 1) {

                    map.fitBounds(bounds, {
                        padding: [40, 40]
                    });

                } else if (bounds.length === 1) {

                    map.setView(bounds[0], 17);

                }

                firstLoad = false;
            }


        } catch (err) {

            console.error("Live Tracking Error:", err);

        }

    }
let loading = false;

async function refreshLoop() {

    if (!loading) {

        loading = true;

        try {
            await loadLive();
        } finally {
            loading = false;
        }

    }

    setTimeout(refreshLoop, 2000);
}

refreshLoop();

document
    .getElementById("searchGuard")
    .addEventListener("input", loadLive);