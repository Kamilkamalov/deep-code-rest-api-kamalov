from locust import HttpUser, task, between
import random
import uuid


class DeviceUser(HttpUser):
    wait_time = between(0.1, 0.5)

    def on_start(self):
        # создаём пользователя на старте каждого виртуального юзера
        self.username = f"user-{uuid.uuid4().hex[:6]}"

        res = self.client.post(
            "/users",
            json={"name": self.username}
        )

        if res.status_code == 200:
            self.user_id = res.json()["id"]
        else:
            self.user_id = random.randint(1, 3)

        self.device_id = f"device-{uuid.uuid4().hex[:6]}"

        # привязка устройства
        self.client.post(
            f"/devices/{self.device_id}/bind/{self.user_id}"
        )

    @task(3)
    def send_measurement(self):
        self.client.post(
            f"/devices/{self.device_id}/data",
            json={
                "x": random.random() * 100,
                "y": random.random() * 100,
                "z": random.random() * 100,
            },
        )

    @task(1)
    def get_stats(self):
        self.client.get(f"/devices/{self.device_id}/stats")

    @task(1)
    def get_user_stats(self):
        self.client.get(f"/users/{self.user_id}/stats")