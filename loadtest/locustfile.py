from locust import HttpUser, task, between

class WebsiteLoadUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def load_home(self):
        self.client.get("/")
