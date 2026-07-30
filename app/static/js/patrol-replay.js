let replayMarker = null;
let replayPolyline = null;
let replayTimer = null;

let currentIndex = 0;

const replayRoute = [];

function drawPoint(point) {

    if (!point) return;

    const latlng = L.latLng(point.lat, point.lng);

    if (!replayMarker) {

        replayMarker = L.circleMarker(latlng, {
            radius: 9,
            color: "#0dcaf0",
            fillColor: "#0dcaf0",
            fillOpacity: 1
        }).addTo(map);

    } else {

        replayMarker.setLatLng(latlng);

    }

    replayRoute.push(latlng);

    if (!replayPolyline) {

        replayPolyline = L.polyline(replayRoute, {
            color: "red",
            weight: 6
        }).addTo(map);

    } else {

        replayPolyline.setLatLngs(replayRoute);

    }

    replayMarker
        .bindPopup(`<b>${point.name}</b><br>${point.time}`)
        .openPopup();

    map.flyTo(latlng, map.getZoom(), {
        animate: true,
        duration: 0.7
    });

}

function playReplay() {
    if (window.staticRoute) {
        map.removeLayer(window.staticRoute);
        window.staticRoute = null;
    }
    if (!Array.isArray(replayPoints) || replayPoints.length === 0) {
        console.log("No replay points");
        return;
    }

    if (replayTimer) return;

    replayTimer = setInterval(() => {

        if (currentIndex >= replayPoints.length) {

            pauseReplay();
            return;

        }

        drawPoint(replayPoints[currentIndex]);

        currentIndex++;

    }, 1000);

}

function pauseReplay() {

    if (replayTimer) {

        clearInterval(replayTimer);

        replayTimer = null;

    }

}

function resetReplay() {

    pauseReplay();

    currentIndex = 0;

    replayRoute.length = 0;

    if (replayMarker) {

        map.removeLayer(replayMarker);

        replayMarker = null;

    }

    if (replayPolyline) {

        map.removeLayer(replayPolyline);

        replayPolyline = null;

    }

}

document.addEventListener("DOMContentLoaded", () => {

    document.getElementById("btnReplay")?.addEventListener("click", playReplay);

    document.getElementById("btnPause")?.addEventListener("click", pauseReplay);

    document.getElementById("btnReset")?.addEventListener("click", resetReplay);

});