"""End-to-end API tests: auth, profile, nutrition, food, diet plans,
tracking, and the trainer-client connection flow."""

import uuid
from datetime import date

import pytest

from app.core.database import SessionLocal
from app.models.user import User, UserRole


def _register_and_login(client, email, full_name="Test User"):
    r = client.post("/api/v1/register", json={
        "email": email, "password": "Test1234!", "full_name": full_name,
    })
    assert r.status_code == 201, r.text
    r = client.post("/api/v1/login", json={"email": email, "password": "Test1234!"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def _set_role(email, role):
    db = SessionLocal()
    user = db.query(User).filter(User.email == email).first()
    user.role = role
    db.commit()
    db.close()


def _make_admin(client, email):
    _set_role(email, UserRole.ADMIN)
    r = client.post("/api/v1/login", json={"email": email, "password": "Test1234!"})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


def _make_trainer(client, email):
    _set_role(email, UserRole.TRAINER)
    r = client.post("/api/v1/login", json={"email": email, "password": "Test1234!"})
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


@pytest.fixture()
def user_headers(client):
    email = f"user-{uuid.uuid4().hex[:8]}@test.com"
    return _register_and_login(client, email), email


@pytest.fixture()
def admin_headers(client):
    email = f"admin-{uuid.uuid4().hex[:8]}@test.com"
    _register_and_login(client, email)
    return _make_admin(client, email), email


class TestAuth:
    def test_register_login_me(self, client):
        email = f"auth-{uuid.uuid4().hex[:8]}@test.com"
        r = client.post("/api/v1/register", json={
            "email": email, "password": "Test1234!", "full_name": "Auth Test",
        })
        assert r.status_code == 201

        r = client.post("/api/v1/login", json={"email": email, "password": "Test1234!"})
        assert r.status_code == 200
        tokens = r.json()
        assert "access_token" in tokens and "refresh_token" in tokens

        headers = {"Authorization": f"Bearer {tokens['access_token']}"}
        r = client.get("/api/v1/me", headers=headers)
        assert r.status_code == 200
        assert r.json()["email"] == email

    def test_login_wrong_password(self, client):
        email = f"bad-{uuid.uuid4().hex[:8]}@test.com"
        client.post("/api/v1/register", json={
            "email": email, "password": "Test1234!", "full_name": "Bad Test",
        })
        r = client.post("/api/v1/login", json={"email": email, "password": "WrongPass1!"})
        assert r.status_code == 401

    def test_me_requires_token(self, client):
        r = client.get("/api/v1/me")
        assert r.status_code == 401


class TestProfileAndNutrition:
    def test_profile_create_and_nutrition_targets(self, client, user_headers):
        headers, _ = user_headers
        r = client.put("/api/v1/profile/", headers=headers, json={
            "age": 30, "sex": "female", "height_cm": 165, "current_weight_kg": 65,
            "target_weight_kg": 60, "activity_level": "light", "fitness_goal": "weight_loss",
        })
        assert r.status_code == 200, r.text

        r = client.get("/api/v1/profile/", headers=headers)
        assert r.status_code == 200
        assert r.json()["current_weight_kg"] == 65

        r = client.get("/api/v1/profile/nutrition-targets", headers=headers)
        assert r.status_code == 200, r.text
        targets = r.json()
        assert targets["calories"] >= 1200
        assert targets["protein_g"] > 0 and targets["fat_g"] > 0 and targets["carbs_g"] > 0

    def test_nutrition_targets_without_profile_404(self, client, user_headers):
        headers, _ = user_headers
        r = client.get("/api/v1/profile/nutrition-targets", headers=headers)
        assert r.status_code == 404

    def test_nutrition_targets_missing_fields_400(self, client, user_headers):
        headers, _ = user_headers
        client.put("/api/v1/profile/", headers=headers, json={"age": 25})
        r = client.get("/api/v1/profile/nutrition-targets", headers=headers)
        assert r.status_code == 400
        assert "missing" in r.json()["detail"].lower()


class TestFood:
    def test_category_admin_only(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        user, _ = user_headers

        r = client.post("/api/v1/foods/categories", headers=user,
                        json={"name": f"Cat-{uuid.uuid4().hex[:6]}"})
        assert r.status_code == 403

        r = client.post("/api/v1/foods/categories", headers=admin,
                        json={"name": f"Cat-{uuid.uuid4().hex[:6]}"})
        assert r.status_code == 201

    def test_food_crud_and_search(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        user, _ = user_headers

        r = client.post("/api/v1/foods/categories", headers=admin,
                        json={"name": f"Search-{uuid.uuid4().hex[:6]}"})
        cat_id = r.json()["id"]

        r = client.post("/api/v1/foods/", headers=admin, json={
            "name": "Oatmeal", "category_id": cat_id,
            "calories_per_100g": 389, "protein_g_per_100g": 16.9,
            "carbs_g_per_100g": 66.3, "fat_g_per_100g": 6.9,
            "fiber_g_per_100g": 10.6, "sugar_g_per_100g": 0.99,
            "sodium_mg_per_100g": 2,
        })
        assert r.status_code == 201, r.text

        r = client.get("/api/v1/foods/", headers=user, params={"search": "oatmeal"})
        assert r.status_code == 200
        assert any(f["name"] == "Oatmeal" for f in r.json())

        r = client.post("/api/v1/foods/", headers=user, json={"name": "Nope"})
        assert r.status_code == 403


class TestDietPlan:
    def test_plan_lifecycle_with_foods(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        headers, _ = user_headers

        r = client.post("/api/v1/foods/categories", headers=admin,
                        json={"name": f"Plan-{uuid.uuid4().hex[:6]}"})
        cat_id = r.json()["id"]
        r = client.post("/api/v1/foods/", headers=admin, json={
            "name": "Rice", "category_id": cat_id,
            "calories_per_100g": 130, "protein_g_per_100g": 2.7,
            "carbs_g_per_100g": 28, "fat_g_per_100g": 0.3,
            "fiber_g_per_100g": 0.4, "sugar_g_per_100g": 0.1,
            "sodium_mg_per_100g": 1,
        })
        food_id = r.json()["id"]

        r = client.post("/api/v1/diet-plans/", headers=headers, json={
            "name": "Bulk Plan", "target_calories": 3000,
            "target_protein_g": 180, "target_carbs_g": 350, "target_fat_g": 90,
        })
        assert r.status_code == 201, r.text
        plan_id = r.json()["id"]

        r = client.post(f"/api/v1/diet-plans/{plan_id}/foods", headers=headers, json={
            "food_id": food_id, "meal_type": "dinner", "quantity_g": 250,
        })
        assert r.status_code == 201, r.text

        r = client.get(f"/api/v1/diet-plans/{plan_id}/with-foods", headers=headers)
        assert r.status_code == 200
        assert len(r.json()["foods"]) == 1
        assert r.json()["foods"][0]["quantity_g"] == 250

        r = client.delete(f"/api/v1/diet-plans/{plan_id}/foods/{food_id}", headers=headers)
        assert r.status_code == 204

    def test_plan_ownership_enforced(self, client, user_headers):
        headers, email = user_headers
        other = f"other-{uuid.uuid4().hex[:8]}@test.com"
        other_headers = _register_and_login(client, other)

        r = client.post("/api/v1/diet-plans/", headers=headers, json={
            "name": "Private", "target_calories": 2000,
            "target_protein_g": 100, "target_carbs_g": 200, "target_fat_g": 60,
        })
        plan_id = r.json()["id"]

        r = client.get(f"/api/v1/diet-plans/{plan_id}", headers=other_headers)
        assert r.status_code == 403


class TestTracking:
    def test_meal_water_weight_flow(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        headers, _ = user_headers
        today = str(date.today())

        # food
        r = client.post("/api/v1/foods/categories", headers=admin,
                        json={"name": f"Track-{uuid.uuid4().hex[:6]}"})
        cat_id = r.json()["id"]
        r = client.post("/api/v1/foods/", headers=admin, json={
            "name": "Banana", "category_id": cat_id,
            "calories_per_100g": 89, "protein_g_per_100g": 1.1,
            "carbs_g_per_100g": 22.8, "fat_g_per_100g": 0.3,
            "fiber_g_per_100g": 2.6, "sugar_g_per_100g": 12.2,
            "sodium_mg_per_100g": 1,
        })
        food_id = r.json()["id"]

        # meal
        r = client.post("/api/v1/meals/", headers=headers, json={
            "food_id": food_id, "food_name": "Banana", "meal_type": "breakfast",
            "date": today, "quantity_g": 120,
        })
        assert r.status_code == 201, r.text
        assert abs(r.json()["calories"] - 89 * 1.2) < 0.5

        r = client.get("/api/v1/meals/summary", headers=headers, params={"summary_date": today})
        assert r.status_code == 200
        assert r.json()["total_calories"] > 0

        # water
        r = client.post("/api/v1/water/", headers=headers, json={"amount_ml": 300, "date": today})
        assert r.status_code == 201
        r = client.get("/api/v1/water/summary", headers=headers, params={"summary_date": today})
        assert r.json()["total_ml"] == 300

        # weight
        r = client.post("/api/v1/weight/", headers=headers, json={"weight_kg": 70, "date": today})
        assert r.status_code == 201
        r = client.post("/api/v1/weight/", headers=headers, json={"weight_kg": 69, "date": today})
        assert r.status_code == 201
        r = client.get("/api/v1/weight/progress", headers=headers)
        prog = r.json()
        assert prog["entries_count"] == 2
        assert prog["change_kg"] == -1.0


class TestRecipes:
    def _make_food(self, client, admin, name, cal, p, c, f):
        r = client.post("/api/v1/foods/categories", headers=admin,
                        json={"name": f"Rec-{uuid.uuid4().hex[:6]}"})
        cat_id = r.json()["id"]
        r = client.post("/api/v1/foods/", headers=admin, json={
            "name": name, "category_id": cat_id,
            "calories_per_100g": cal, "protein_g_per_100g": p,
            "carbs_g_per_100g": c, "fat_g_per_100g": f,
            "fiber_g_per_100g": 0, "sugar_g_per_100g": 0, "sodium_mg_per_100g": 0,
        })
        assert r.status_code == 201, r.text
        return r.json()["id"]

    def test_recipe_lifecycle(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        headers, _ = user_headers

        chicken = self._make_food(client, admin, "Chicken", 165, 31, 0, 3.6)
        rice = self._make_food(client, admin, "Rice", 130, 2.7, 28, 0.3)

        r = client.post("/api/v1/recipes/", headers=headers, json={
            "name": "Chicken & Rice", "servings": 2, "difficulty": "easy",
            "instructions": "1. Cook.\n2. Eat.",
            "items": [
                {"food_id": chicken, "quantity_g": 300},
                {"food_id": rice, "quantity_g": 200},
            ],
        })
        assert r.status_code == 201, r.text
        recipe = r.json()
        assert len(recipe["items"]) == 2
        # 300g chicken (495 kcal) + 200g rice (260 kcal) = 755 / 2 servings
        assert abs(recipe["calories_per_serving"] - 377.5) < 0.5
        recipe_id = recipe["id"]

        # list / get
        r = client.get("/api/v1/recipes/", headers=headers)
        assert r.status_code == 200 and len(r.json()) >= 1
        r = client.get(f"/api/v1/recipes/{recipe_id}", headers=headers)
        assert r.status_code == 200

        # add item -> nutrition recalc
        r = client.post(f"/api/v1/recipes/{recipe_id}/items", headers=headers,
                        json={"food_id": rice, "quantity_g": 100})
        assert r.status_code == 201
        # now 755 + 130 = 885 / 2 = 442.5
        assert abs(r.json()["calories_per_serving"] - 442.5) < 0.5

        # remove item -> recalc back
        item_id = r.json()["items"][-1]["id"]
        r = client.delete(f"/api/v1/recipes/{recipe_id}/items/{item_id}", headers=headers)
        assert r.status_code == 200
        assert abs(r.json()["calories_per_serving"] - 377.5) < 0.5

        # update servings -> recalc
        r = client.put(f"/api/v1/recipes/{recipe_id}", headers=headers,
                       json={"servings": 4})
        assert r.status_code == 200
        assert abs(r.json()["calories_per_serving"] - 188.75) < 0.5

        # delete
        r = client.delete(f"/api/v1/recipes/{recipe_id}", headers=headers)
        assert r.status_code == 204

    def test_recipe_privacy(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        headers, _ = user_headers
        other_email = f"other-{uuid.uuid4().hex[:8]}@test.com"
        other_headers = _register_and_login(client, other_email)

        food = self._make_food(client, admin, "Secret Food", 100, 5, 10, 2)
        r = client.post("/api/v1/recipes/", headers=headers, json={
            "name": "Secret Recipe", "servings": 1,
            "items": [{"food_id": food, "quantity_g": 100}],
        })
        recipe_id = r.json()["id"]

        # other user can't see private recipe
        r = client.get(f"/api/v1/recipes/{recipe_id}", headers=other_headers)
        assert r.status_code == 403

        # owner makes public -> now visible
        client.put(f"/api/v1/recipes/{recipe_id}", headers=headers, json={"is_public": True})
        r = client.get(f"/api/v1/recipes/{recipe_id}", headers=other_headers)
        assert r.status_code == 200

        # but still not editable
        r = client.put(f"/api/v1/recipes/{recipe_id}", headers=other_headers,
                       json={"name": "Hacked"})
        assert r.status_code == 403

    def test_grocery_list_from_recipe(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        headers, _ = user_headers

        oats = self._make_food(client, admin, "Oats", 389, 16.9, 66.3, 6.9)
        milk = self._make_food(client, admin, "Milk", 42, 3.4, 5, 1)

        r = client.post("/api/v1/recipes/", headers=headers, json={
            "name": "Porridge", "servings": 1,
            "items": [{"food_id": oats, "quantity_g": 80}, {"food_id": milk, "quantity_g": 250}],
        })
        recipe_id = r.json()["id"]

        # build list from recipe
        r = client.post("/api/v1/recipes/grocery-lists", headers=headers, json={
            "name": "Breakfast shopping", "source_recipe_id": recipe_id,
        })
        assert r.status_code == 201, r.text
        gl = r.json()
        assert len(gl["items"]) == 2
        names = {i["food_name"] for i in gl["items"]}
        assert names == {"Oats", "Milk"}
        list_id = gl["id"]

        # toggle item checked
        item_id = gl["items"][0]["id"]
        r = client.patch(
            f"/api/v1/recipes/grocery-lists/{list_id}/items/{item_id}?checked=true",
            headers=headers)
        assert r.status_code == 200
        assert r.json()["items"][0]["checked"] is True

        # duplicate foods merge quantities
        r = client.post("/api/v1/recipes/grocery-lists", headers=headers, json={
            "name": "Merge test",
            "items": [
                {"food_id": oats, "quantity_g": 100},
                {"food_id": oats, "quantity_g": 50},
            ],
        })
        assert r.status_code == 201
        assert len(r.json()["items"]) == 1
        assert abs(r.json()["items"][0]["quantity_g"] - 150) < 0.01

        # delete list
        r = client.delete(f"/api/v1/recipes/grocery-lists/{list_id}", headers=headers)
        assert r.status_code == 204


class TestTrainerFlow:
    def test_invite_accept_clients_trainers(self, client, user_headers):
        headers, user_email = user_headers
        trainer_email = f"trainer-{uuid.uuid4().hex[:8]}@test.com"
        _register_and_login(client, trainer_email, "Trainer X")
        t_headers = _make_trainer(client, trainer_email)

        # invite
        r = client.post("/api/v1/trainer/invite", headers=t_headers,
                        json={"email": user_email, "message": "hi"})
        assert r.status_code == 201, r.text
        conn_id = r.json()["id"]
        assert r.json()["status"] == "pending"

        # pending visible to client
        r = client.get("/api/v1/trainer/pending", headers=headers)
        assert len(r.json()) == 1

        # inviter cannot self-accept
        r = client.post(f"/api/v1/trainer/connections/{conn_id}/respond",
                        headers=t_headers, json={"action": "accept"})
        assert r.status_code == 403

        # client accepts
        r = client.post(f"/api/v1/trainer/connections/{conn_id}/respond",
                        headers=headers, json={"action": "accept"})
        assert r.status_code == 200
        assert r.json()["status"] == "accepted"

        # dashboards
        r = client.get("/api/v1/trainer/clients", headers=t_headers)
        assert r.status_code == 200 and len(r.json()) == 1
        assert r.json()[0]["client_email"] == user_email

        r = client.get("/api/v1/trainer/trainers", headers=headers)
        assert r.status_code == 200 and len(r.json()) == 1

    def test_client_cannot_invite_client(self, client, user_headers):
        headers, email = user_headers
        other_email = f"other-{uuid.uuid4().hex[:8]}@test.com"
        _register_and_login(client, other_email)

        r = client.post("/api/v1/trainer/invite", headers=headers, json={"email": other_email})
        assert r.status_code == 400

    def test_disconnect(self, client, user_headers):
        headers, user_email = user_headers
        trainer_email = f"trainer-{uuid.uuid4().hex[:8]}@test.com"
        _register_and_login(client, trainer_email)
        t_headers = _make_trainer(client, trainer_email)

        r = client.post("/api/v1/trainer/invite", headers=t_headers, json={"email": user_email})
        conn_id = r.json()["id"]
        client.post(f"/api/v1/trainer/connections/{conn_id}/respond",
                    headers=headers, json={"action": "accept"})

        r = client.delete(f"/api/v1/trainer/connections/{conn_id}", headers=t_headers)
        assert r.status_code == 204

        r = client.get("/api/v1/trainer/clients", headers=t_headers)
        assert len(r.json()) == 0


class TestAdmin:
    def test_admin_list_users(self, client, admin_headers):
        admin, _ = admin_headers
        r = client.get("/api/v1/admin/users", headers=admin)
        assert r.status_code == 200
        assert isinstance(r.json(), list)

    def test_admin_get_user_by_id(self, client, admin_headers):
        admin, admin_email = admin_headers
        r = client.get("/api/v1/admin/users", headers=admin)
        user_id = r.json()[0]["id"]

        r = client.get(f"/api/v1/admin/users/{user_id}", headers=admin)
        assert r.status_code == 200
        assert r.json()["email"] == admin_email or "id" in r.json()

    def test_admin_stats(self, client, admin_headers):
        admin, _ = admin_headers
        r = client.get("/api/v1/admin/stats", headers=admin)
        assert r.status_code == 200
        stats = r.json()
        assert "total_users" in stats
        assert "active_users" in stats

    def test_admin_role_update(self, client, admin_headers, user_headers):
        admin, _ = admin_headers
        user, _ = user_headers

        # Get user ID first
        r = client.get("/api/v1/admin/users", headers=admin)
        user_id = r.json()[0]["id"]

        # Demote user to trainer
        r = client.patch(f"/api/v1/admin/users/{user_id}/role", headers=admin,
                        json={"role": "trainer"})
        assert r.status_code == 200

        # Promote back to user
        r = client.patch(f"/api/v1/admin/users/{user_id}/role", headers=admin,
                        json={"role": "user"})
        assert r.status_code == 200

    def test_admin_status_update(self, client, admin_headers, user_headers):
        admin, _ = admin_headers

        # Get a regular user's ID
        from app.core.database import SessionLocal
        from app.models.user import User
        db = SessionLocal()
        regular_user = db.query(User).filter(User.role == "user").first()
        if regular_user:
            db.close()
            user_id = regular_user.id
        else:
            db.close()
            # Get user ID from list
            r = client.get("/api/v1/admin/users", headers=admin)
            user_id = r.json()[0]["id"]

        r = client.patch(f"/api/v1/admin/users/{user_id}/status", headers=admin,
                        json={"is_active": False})
        assert r.status_code == 200

    def test_non_admin_cannot_access_admin(self, client, user_headers):
        headers, _ = user_headers
        r = client.get("/api/v1/admin/users", headers=headers)
        assert r.status_code == 403

    def test_admin_no_self_promotion(self, client, admin_headers):
        admin, admin_email = admin_headers
        db = SessionLocal()
        admin_user = db.query(User).filter(User.email == admin_email).first()
        admin_id = admin_user.id
        db.close()

        r = client.patch(f"/api/v1/admin/users/{admin_id}/role", headers=admin,
                        json={"role": "trainer"})
        assert r.status_code == 400

    def test_admin_delete_user(self, client, admin_headers):
        admin, _ = admin_headers

        # Get a non-admin user to delete
        db = SessionLocal()
        from app.models.user import User
        target_user = db.query(User).filter(User.role == "user").first()
        if target_user:
            target_id = target_user.id
            db.close()
        else:
            db.close()
            # Get user ID from list
            r = client.get("/api/v1/admin/users", headers=admin)
            users = r.json()
            for u in users:
                if u.get("role") != "admin":
                    target_id = u["id"]
                    break
            else:
                pytest.skip("No non-admin user to delete")

        r = client.delete(f"/api/v1/admin/users/{target_id}", headers=admin)
        assert r.status_code == 204
