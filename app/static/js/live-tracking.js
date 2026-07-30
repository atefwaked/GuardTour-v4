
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
    let firstLoad = true;
    async function loadLive() {

        try {

            const response = await fetch("/api/live/dashboard");

            const data = await response.json();
            const total = data.devices.length;

            const online = data.devices.filter(d => d.online).length;

            const offline = total - online;

            const lowBattery = data.devices.filter(d => (d.battery ?? 0) <= 20).length;

            document.getElementById("totalGuards").textContent = total;

            document.getElementById("onlineGuards").textContent = online;

            document.getElementById("offlineGuards").textContent = offline;

            document.getElementById("lowBattery").textContent = lowBattery;

            const list = document.getElementById("guardsList");

            list.innerHTML = "";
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

                const row = document.createElement("a");

                row.className = "list-group-item list-group-item-action";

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

                row.onclick = () => {

                    if (device.latitude == null || device.longitude == null)
                        return;

                    map.flyTo(
                        [
                            device.latitude,
                            device.longitude
                        ],
                        18
                    );

                    if (markers[device.device_code]) {
                        markers[device.device_code].openPopup();
                    }

                };

                list.appendChild(row);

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

                if (markers[device.device_code]) {

                    markers[device.device_code]
                        .setLatLng([
                            device.latitude,
                            device.longitude
                        ])
                        .setIcon(markerIcon)
                        .setPopupContent(popup);

                } else {
                    markers[device.device_code] = L.marker(
                        [
                            device.latitude,
                            device.longitude
                        ],
                        {
                            icon: markerIcon
                        }
                    )
                        .addTo(map)
                        .bindPopup(popup);

                }

            });
            for (const code in markers) {

                if (!activeDevices.has(code)) {

                    map.removeLayer(markers[code]);
                    delete markers[code];

                }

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

    loadLive();

    setInterval(loadLive, 2000);
    document
        .getElementById("searchGuard")
        .addEventListener("input", loadLive);
