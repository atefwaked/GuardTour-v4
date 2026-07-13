from math import radians, sin, cos, sqrt, atan2


class GPSService:

    EARTH_RADIUS = 6371000  # meters

    @staticmethod
    def distance(
        lat1: float,
        lon1: float,
        lat2: float,
        lon2: float,
    ) -> float:

        lat1 = radians(lat1)
        lon1 = radians(lon1)
        lat2 = radians(lat2)
        lon2 = radians(lon2)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = (
            sin(dlat / 2) ** 2
            + cos(lat1)
            * cos(lat2)
            * sin(dlon / 2) ** 2
        )

        c = 2 * atan2(
            sqrt(a),
            sqrt(1 - a),
        )

        return GPSService.EARTH_RADIUS * c

    @staticmethod
    def inside_radius(
        current_lat,
        current_lon,
        checkpoint_lat,
        checkpoint_lon,
        radius=20,
    ):

        if (
            current_lat is None
            or current_lon is None
            or checkpoint_lat is None
            or checkpoint_lon is None
        ):
            return False, None

        distance = GPSService.distance(
            current_lat,
            current_lon,
            checkpoint_lat,
            checkpoint_lon,
        )

        return (
            distance <= radius,
            round(distance, 2),
        )