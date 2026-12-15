import requests

class Booker:

    def __init__(self, url='https://restful-booker.herokuapp.com'):
        self.url = url

    def create_booking(self, booking_data):
        return requests.post(f'{self.url}/booking', json=booking_data)

    def get_booking(self):
        return requests.get(f'{self.url}/booking')
    
    def get_booking_by_id(self, id_booking):
        return requests.get(f'{self.url}/booking/{id_booking}')

    def put_update_booking(self, id_booking, token, put_booking_data):
        return requests.put(f'{self.url}/booking/{id_booking}', headers={'Cookie': f'token={token}'}, json=put_booking_data)

    def patch_update_booking(self, id_booking, token, patch_booking_data):
        return requests.patch(f'{self.url}/booking/{id_booking}', headers={'Cookie': f'token={token}'}, json=patch_booking_data)

    def delete_booking(self, id_booking, token):
        return requests.delete(f'{self.url}/booking/{id_booking}', headers={'Cookie': f'token={token}'})

    def get_token(self, username, password):
        return requests.post(f'{self.url}/auth', json={'username': username, 'password': password})