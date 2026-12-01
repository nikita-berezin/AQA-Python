import requests

class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.token = None

    def authenticate(self):
        """Получает токен и сохраняет его в сессии"""
        response = self.session.post(
            f'{self.base_url}/auth',
            json={"username": "admin", "password": "password123"},
            timeout=10
        )
        if response.status_code == 200:
            self.token = response.json().get('token')
            # Сохраняем токен в куки сессии
            self.session.cookies.set('token', self.token)
        return response

    def create_booking(self, data):
        return self.session.post(f'{self.base_url}/booking', json=data, timeout=10)

    def get_booking(self, booking_id):
        return self.session.get(f'{self.base_url}/booking/{booking_id}', timeout=10)

    def update_booking(self, booking_id, data):
        return self.session.put(f'{self.base_url}/booking/{booking_id}', json=data, timeout=10)

    def partial_update_booking(self, booking_id, data):
        return self.session.patch(f'{self.base_url}/booking/{booking_id}', json=data, timeout=10)

    def delete_booking(self, booking_id):
        return self.session.delete(f'{self.base_url}/booking/{booking_id}', timeout=10)

    def close(self):
        """Закрывает сессию"""
        self.session.close()