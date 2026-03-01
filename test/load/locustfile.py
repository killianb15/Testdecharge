from locust import HttpUser, task, between
import random


class UserAPITest(HttpUser):
    """Tests de charge couvrant tous les endpoints de l'API BFD."""

    wait_time = between(1, 3)
    host = "http://localhost:3000"

    created_ids = []
    existing_ids = [1, 2, 3]

    # ── Page d'accueil ──

    @task(3)
    def get_homepage(self):
        self.client.get("/")

    # ── Swagger / Documentation ──

    @task(1)
    def get_swagger_docs(self):
        self.client.get("/api-docs/", name="/api-docs")

    # ── GET tous les utilisateurs ──

    @task(5)
    def get_all_users(self):
        self.client.get("/api/users")

    # ── GET un utilisateur par ID ──

    @task(3)
    def get_single_user(self):
        all_ids = self.existing_ids + self.created_ids
        user_id = random.choice(all_ids)
        self.client.get(f"/api/users/{user_id}", name="/api/users/:id")

    # ── GET utilisateur inexistant (test 404) ──

    @task(1)
    def get_nonexistent_user(self):
        with self.client.get(
            "/api/users/999999",
            name="/api/users/:id [404]",
            catch_response=True,
        ) as response:
            if response.status_code == 404:
                response.success()

    # ── POST créer un utilisateur (formulaire) ──

    @task(2)
    def create_user(self):
        rand = random.randint(1000, 99999)
        with self.client.post(
            "/api/users",
            json={
                "first_name": f"Test{rand}",
                "last_name": f"User{rand}",
                "email": f"test{rand}@loadtest.com",
            },
            catch_response=True,
        ) as response:
            if response.status_code == 201:
                data = response.json()
                self.created_ids.append(data["id"])
                response.success()

    # ── POST avec données invalides (test 400) ──

    @task(1)
    def create_user_invalid(self):
        with self.client.post(
            "/api/users",
            json={"first_name": "OnlyFirst"},
            name="/api/users [400]",
            catch_response=True,
        ) as response:
            if response.status_code == 400:
                response.success()

    # ── PUT mettre à jour un utilisateur ──

    @task(1)
    def update_user(self):
        if not self.created_ids:
            return
        user_id = random.choice(self.created_ids)
        self.client.put(
            f"/api/users/{user_id}",
            json={
                "first_name": "Updated",
                "last_name": "User",
                "email": f"updated{random.randint(1000, 99999)}@loadtest.com",
            },
            name="/api/users/:id [PUT]",
        )

    # ── DELETE supprimer un utilisateur ──

    @task(1)
    def delete_user(self):
        if not self.created_ids:
            return
        user_id = self.created_ids.pop()
        self.client.delete(
            f"/api/users/{user_id}",
            name="/api/users/:id [DELETE]",
        )
