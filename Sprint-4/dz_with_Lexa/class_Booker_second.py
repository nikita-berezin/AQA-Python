import requests

url = "https://restful-booker.herokuapp.com"


class Booker:

    def __init__(self, url=url):
        self.url = url

    def create_booking(self, data):
        return requests.post(f"{self.url}/booking", json=data)

    def get_booking(self):
        return requests.get(f"{self.url}/booking")

    def get_booking_by_id(self, booking_id):
        return requests.get(f"{self.url}/booking/{booking_id}")

    def get_token(self, username, password):
        response = requests.post(
            f"{self.url}/auth", json={"username": username, "password": password}
        ).json()
        return response['token']

    def put_update_booking(self, booking_id, token, put_update_data):
        return requests.put(
            f"{self.url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            json=put_update_data,
        )

    def patch_update_booking(self, booking_id, token, patch_update_data):
        return requests.patch(
            f"{self.url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            json=patch_update_data,
        )

    def delete_booking(self, booking_id, token):
        return requests.delete(
            f"{self.url}/booking/{booking_id}", headers={"Cookie": f"token={token}"}
        )
