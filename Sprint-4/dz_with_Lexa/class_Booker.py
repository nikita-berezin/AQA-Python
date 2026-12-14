import requests


class Booker:

    def get_token(self, home_page, username, password):
        token = requests.post(
            f"{home_page}/auth", json={"username": username, "password": password}
        ).json()

        return token["token"]

    def create_booking(self, home_page):
        create_booking = requests.post(
            f"{home_page}/booking",
            json={
                "firstname": "Jim",
                "lastname": "Brown",
                "totalprice": 111,
                "depositpaid": True,
                "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
                "additionalneeds": "Breakfast",
            },
        ).json()

        return create_booking

    def get_booking(self, home_page):
        get_booking = requests.get(f"{home_page}/booking").json()

        return get_booking


    def booking_id(self, home_page):
        booking_id = self.create_booking(home_page)["bookingid"]
        get_booking_id = requests.get(f"{home_page}/booking/{booking_id}").json()

        return get_booking_id

    def update_booking(self, home_page, get_token):
        booking_id = self.create_booking["bookingid"]
        update_booking = requests.put(
            f"{home_page}/booking/{booking_id}",
            headers={"Cookie": get_token},
            json={
                "firstname": "James",
                "lastname": "Brown",
                "totalprice": 111,
                "depositpaid": True,
                "bookingdates": {"checkin": "2018-01-01", "checkout": "2019-01-01"},
                "additionalneeds": "Breakfast",
            },
        ).json()

        return update_booking

    def update_booking(self, home_page, get_token):
        booking_id = self.create_booking["bookingid"]
        patch_booking = requests.put(
            f"{home_page}/booking/{booking_id}",
            headers={"Cookie": get_token},
            json={"firstname": "James", "lastname": "Brown"},
        ).json()

        return patch_booking

    def delete_booking(self, home_page):
        booking_id = self.create_booking["bookingid"]
        requests.delete(f'{home_page}/booking/:{booking_id}')
