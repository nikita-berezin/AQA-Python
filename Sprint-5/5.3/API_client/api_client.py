import requests


class BookingClient:
    def __init__(self, base_url, timeout=10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        self.session = requests.Session()
        self.session.headers.update(
            {
                "Accept": "application/json",
            }
        )

    def get_bookings(self):
        return self.session.get(
            f"{self.base_url}/booking",
            timeout=self.timeout,
        )

    def get_booking(self, booking_id):
        return self.session.get(
            f"{self.base_url}/booking/{booking_id}",
            timeout=self.timeout,
        )

    def create_booking(self, data):
        return self.session.post(
            f"{self.base_url}/booking",
            json=data,
            timeout=self.timeout,
        )

    def find_bookings(self, firstname):
        return self.session.get(
            f"{self.base_url}/booking",
            params={"firstname": firstname},
            timeout=self.timeout,
        )

    def close(self):
        self.session.close()
