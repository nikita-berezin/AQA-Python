import pytest
import requests

url = "https://restful-booker.herokuapp.com"


class Booker:

    def __init__(self, url=url):
        self.url = url

    def create_booking(self, data):
        return requests.post(f"{self.url}/booking", json=data)

    def get_booking_by_id(self, booking_id):
        return requests.get(f"{self.url}/booking/{booking_id}")

    def get_booking(self):
        return requests.get(f"{self.url}/booking")

    def get_token(self, username, password):
        response = requests.post(
            f"{self.url}/auth", json={"username": username, "password": password}
        )
        return response.json()["token"]

    def put_update(self, booking_id, token, data):
        return requests.put(
            f"{self.url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            json=data,
        )

    def patch_update(self, booking_id, token, data):
        return requests.patch(
            f"{self.url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            json=data,
        )

    def delete_booking(self, booking_id, token):
        return requests.delete(
            f"{self.url}/booking/{booking_id}", headers={"Cookie": f"token={token}"}
        )
