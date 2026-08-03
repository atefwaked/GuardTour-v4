console.log("Patrol Replay JS Loaded");

let replayMap;

let patrolMarker = null;

let replayPolyline = null;

let replayCircles = [];
// بيانات الـ Replay
let replayPoints = [];

let replayIndex = 0;

let replayTimer = null;

let replaySpeed = 1000;

let replayPaused = false;

let selectedPatrol = null;
document.addEventListener("DOMContentLoaded", () => {

    console.log("DOM Loaded");

    initMap();

    loadPatrols();

});

function initMap() {

    replayMap = L.map("replayMap").setView(
        [30.0444, 31.2357],
        15
    );

    L.tileLayer(
        "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
        {
            maxZoom: 19
        }
    ).addTo(replayMap);

}

async function loadPatrols() {

    console.log("Loading Patrols...");

    const response = await fetch("/api/patrol-replay/list");

    const patrols = await response.json();

    const list = document.getElementById("patrolList");

    list.innerHTML = "";

    patrols.forEach((p) => {

        const statusColor =
            p.status === "Completed"
                ? "success"
                : p.status === "Running"
                ? "warning"
                : "secondary";

        const item = document.createElement("div");

        item.className = "list-group-item p-3";

        item.innerHTML = `

            <div class="d-flex justify-content-between align-items-center">

                <strong>${p.patrol}</strong>

                <span class="badge bg-${statusColor}">
                    ${p.status}
                </span>

            </div>

            <div class="mt-2">

                <i class="fa-solid fa-user"></i>

                ${p.guard || "-"}

            </div>

            <small class="text-muted">

                ${p.started || "-"}

            </small>

        `;

        item.onclick = () => {

            document
                .querySelectorAll("#patrolList .list-group-item")
                .forEach(x => x.classList.remove("active"));

            item.classList.add("active");

            selectedPatrol = p;

            updateTripInformation(p);

            loadReplay(p.id);

        };

        list.appendChild(item);

    });

}

function updateTripInformation(p){

    document.getElementById("tripGuard").textContent =
        p.guard || "-";

    document.getElementById("tripPatrol").textContent =
        p.patrol || "-";

    const statusCell =
        document.getElementById("tripStatus");

    if(p.status === "Completed"){

        statusCell.innerHTML =
            '<span class="badge bg-success">Completed</span>';

    }
    else if(p.status === "Running"){

        statusCell.innerHTML =
            '<span class="badge bg-warning text-dark">Running</span>';

    }
    else{

        statusCell.innerHTML =
            '<span class="badge bg-secondary">'+
            p.status+
            '</span>';

    }

    document.getElementById("tripStarted").textContent =
        p.started || "-";

    document.getElementById("tripCompleted").textContent =
        p.completed || "-";

    document.getElementById("tripCheckpoints").textContent =
        p.checkpoints;

    document.getElementById("replayProgress").style.width =
        "0%";

    document.getElementById("replayProgress").textContent =
        "0%";

}

async function loadReplay(id){

    console.log("Loading Replay:",id);

    const response =
        await fetch(`/api/patrol-replay/${id}`);
    const points =
        await response.json();

         replayPoints = points;

         replayIndex = 0;

console.log(points);

    replayCircles.forEach(c=>{

        replayMap.removeLayer(c);

    });

    replayCircles=[];

    if(replayPolyline){

        replayMap.removeLayer(replayPolyline);

    }

    if(patrolMarker){

        replayMap.removeLayer(patrolMarker);

    }

    if(points.length===0){

        return;

    }

    const latlngs=[];

    points.forEach(p=>{

        latlngs.push([
            p.latitude,
            p.longitude
        ]);
const circle = L.circleMarker(

    [
        p.latitude,
        p.longitude
    ],

    {
        radius:6,
        color:"#0d6efd",
        fillColor:"#0d6efd",
        fillOpacity:1
    }

);

circle.replayIndex = replayCircles.length;

circle.addTo(replayMap)
.bindPopup(

    `<b>${p.checkpoint}</b><br>
     Sequence : ${p.sequence}`

);

        replayCircles.push(circle);

    });

    replayPolyline = L.polyline(
    [],
    {
        color: "#0d6efd",
        weight: 5
    }
).addTo(replayMap);
const path = replayPoints
    .slice(0, replayIndex + 1)
    .map(p => [
        p.latitude,
        p.longitude
    ]);

replayPolyline.setLatLngs(path);
const bounds = L.latLngBounds(

    replayPoints.map(p => [
        p.latitude,
        p.longitude
    ])

);

replayMap.fitBounds(
    bounds,
    {
        padding: [60, 60]
    }
);

    patrolMarker=L.marker(

        latlngs[0]

    ).addTo(replayMap);

}
function resetReplay() {

    if (replayPoints.length === 0) {
        return;
    }

    replayIndex = 0;
    if (replayPolyline) {

    replayPolyline.setLatLngs([]);

    replayPolyline.addLatLng([
        replayPoints[0].latitude,
        replayPoints[0].longitude
    ]);

}
    if (replayTimer) {

    clearInterval(replayTimer);

    replayTimer = null;

}

    if (patrolMarker) {

        patrolMarker.setLatLng([
            replayPoints[0].latitude,
            replayPoints[0].longitude
        ]);

    }

    document.getElementById("replayProgress").style.width = "0%";
    document.getElementById("replayProgress").innerHTML = "0%";

}
document.getElementById("btnReset").onclick = resetReplay;

document.getElementById("btnPlay").onclick = playReplay;

document.getElementById("btnPause").onclick = pauseReplay;

async function playReplay() {

    if (replayPoints.length < 2) {
    return;
}

if (replayPaused) {

    replayPaused = false;

} else {

    replayIndex = Math.max(replayIndex, 0);

}
    while (replayIndex < replayPoints.length - 1) {

        if (replayPaused) {
            break;
        }

        const start = replayPoints[replayIndex];
        const end = replayPoints[replayIndex + 1];

        const finished = await animateMarker(start, end);

        if (!finished) {
            break;
        }

        replayIndex++;

        replayPolyline.setLatLngs(

            replayPoints
                .slice(0, replayIndex + 1)
                .map(p => [
                    p.latitude,
                    p.longitude
                ])

        );

        replayCircles[replayIndex].setStyle({

            color: "#198754",

            fillColor: "#198754"

        });

        updateProgress();

    }

}


function updateProgress() {

    if (replayPoints.length === 0) {
        return;
    }

    const percent = Math.round(
        ((replayIndex + 1) / replayPoints.length) * 100
    );

    const bar = document.getElementById("replayProgress");

    bar.style.width = percent + "%";

    bar.innerHTML = percent + "%";

}
function pauseReplay() {

    replayPaused = true;

    if (replayTimer) {

        clearInterval(replayTimer);

        replayTimer = null;

    }

}

async function animateMarker(start, end) {

    return new Promise(resolve => {

        let step = 0;

        const steps = 20;

        const interval = replaySpeed / steps;

        const dx = (end.latitude - start.latitude) / steps;

        const dy = (end.longitude - start.longitude) / steps;

        const timer = setInterval(() => {

            if (replayPaused) {

                clearInterval(timer);

                resolve(false);

                return;

            }

            step++;

            patrolMarker.setLatLng([
    start.latitude + dx * step,
    start.longitude + dy * step
]);

replayMap.panTo(
    patrolMarker.getLatLng(),
    {
        animate: true,
        duration: 0.2
    }
);



            if (step >= steps) {

                clearInterval(timer);

                resolve(true);

            }

        }, interval);

    });

}