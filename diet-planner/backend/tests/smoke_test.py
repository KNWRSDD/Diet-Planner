"""Smoke test: register, login, profile, nutrition targets, food CRUD,
diet plan, meal/water/weight tracking, trainer invite flow."""

import io
import json
import sys
from datetime import date

from fastapi.testclient import TestClient

from app.main import app
from app.core.database import SessionLocal
from app.models.user import User, UserRole
from app.models.trainer import TrainerClient

client = TestClient(app)
EMAIL_BASE = "smoke"


def run():
    import uuid
    suffix = uuid.uuid4().hex[:8]
    u_email = f"{EMAIL_BASE}-user-{suffix}@test.com"
    t_email = f"{EMAIL_BASE}-trainer-{suffix}@test.com"

    # ---------- Register user + trainer ----------
    r = client.post("/api/v1/register", json={
        "email": u_email, "password": "Test1234!", "full_name": "Smoke User",
    })
    assert r.status_code == 201, f"register user: {r.status_code} {r.text}"
    r = client.post("/api/v1/register", json={
        "email": t_email, "password": "Test1234!", "full_name": "Smoke Trainer",
    })
    assert r.status_code == 201, f"register trainer: {r.status_code} {r.text}"

    # promote trainer via DB (no admin endpoint yet)
    db = SessionLocal()
    t_user = db.query(User).filter(User.email == t_email).first()
    t_user.role = UserRole.TRAINER
    db.commit()
    db.close()

    # ---------- Login ----------
    r = client.post("/api/v1/login", json={"email": u_email, "password": "Test1234!"})
    assert r.status_code == 200, f"login user: {r.status_code} {r.text}"
    u_tok = {"Authorization": f"Bearer {r.json()['access_token']}"}

    r = client.post("/api/v1/login", json={"email": t_email, "password": "Test1234!"})
    assert r.status_code == 200, f"login trainer: {r.status_code} {r.text}"
    t_tok = {"Authorization": f"Bearer {r.json()['access_token']}"}

    # ---------- Profile ----------
    r = client.put("/api/v1/profile/", headers=u_tok, json={
        "age": 28, "sex": "male", "height_cm": 178, "current_weight_kg": 80,
        "target_weight_kg": 72, "activity_level": "moderate", "fitness_goal": "weight_loss",
    })
    assert r.status_code == 200, f"profile: {r.status_code} {r.text}"

    # ---------- Nutrition targets ----------
    r = client.get("/api/v1/profile/nutrition-targets", headers=u_tok)
    assert r.status_code == 200, f"nutrition-targets: {r.status_code} {r.text}"
    targets = r.json()
    print(f"  nutrition targets: {targets['calories']} kcal, P{targets['protein_g']} C{targets['carbs_g']} F{targets['fat_g']}")
    assert targets["calories"] >= 1200

    # ---------- Food category + food (admin-only write; expect 403) ----------
    r = client.post("/api/v1/foods/categories", headers=u_tok, json={"name": "Proteins"})
    assert r.status_code == 403, f"category as user should 403: {r.status_code} {r.text}"

    db = SessionLocal()
    u_db = db.query(User).filter(User.email == u_email).first()
    u_db.role = UserRole.ADMIN
    db.commit()
    db.close()
    # re-login to refresh token claims
    r = client.post("/api/v1/login", json={"email": u_email, "password": "Test1234!"})
    u_tok = {"Authorization": f"Bearer {r.json()['access_token']}"}

    r = client.post("/api/v1/foods/categories", headers=u_tok, json={"name": f"Proteins {suffix}"})
    assert r.status_code == 201, f"category create: {r.status_code} {r.text}"
    cat_id = r.json()["id"]

    r = client.post("/api/v1/foods/", headers=u_tok, json={
        "name": "Chicken Breast", "category_id": cat_id,
        "calories_per_100g": 165, "protein_g_per_100g": 31,
        "carbs_g_per_100g": 0, "fat_g_per_100g": 3.6,
        "fiber_g_per_100g": 0, "sugar_g_per_100g": 0, "sodium_mg_per_100g": 74,
    })
    assert r.status_code == 201, f"food create: {r.status_code} {r.text}"
    food_id = r.json()["id"]

    r = client.get("/api/v1/foods/", headers=u_tok, params={"search": "chicken"})
    assert r.status_code == 200 and len(r.json()) >= 1, f"food search: {r.status_code} {r.text}"

    # ---------- Diet plan ----------
    r = client.post("/api/v1/diet-plans/", headers=u_tok, json={
        "name": "Cut Plan", "target_calories": 2000, "target_protein_g": 150,
        "target_carbs_g": 180, "target_fat_g": 60, "start_date": str(date.today()),
    })
    assert r.status_code == 201, f"diet plan: {r.status_code} {r.text}"
    plan_id = r.json()["id"]

    r = client.post(f"/api/v1/diet-plans/{plan_id}/foods", headers=u_tok, json={
        "food_id": food_id, "meal_type": "lunch", "quantity_g": 200,
    })
    assert r.status_code == 201, f"plan food add: {r.status_code} {r.text}"

    r = client.get(f"/api/v1/diet-plans/{plan_id}/with-foods", headers=u_tok)
    assert r.status_code == 200 and len(r.json()["foods"]) == 1, f"with-foods: {r.status_code} {r.text}"

    # ---------- Meal tracking ----------
    r = client.post("/api/v1/meals/", headers=u_tok, json={
        "food_id": food_id, "food_name": "Chicken Breast", "meal_type": "lunch",
        "date": str(date.today()), "quantity_g": 150,
    })
    assert r.status_code == 201, f"meal create: {r.status_code} {r.text}"
    meal = r.json()
    assert abs(meal["calories"] - 165 * 1.5) < 1, f"meal calories: {meal['calories']}"
    print(f"  meal entry: {meal['calories']} kcal for 150g chicken")

    r = client.get("/api/v1/meals/summary", headers=u_tok, params={"summary_date": str(date.today())})
    assert r.status_code == 200 and r.json()["total_calories"] > 0, f"meal summary: {r.status_code} {r.text}"

    # ---------- Water tracking ----------
    r = client.post("/api/v1/water/", headers=u_tok, json={"amount_ml": 500, "date": str(date.today())})
    assert r.status_code == 201, f"water create: {r.status_code} {r.text}"
    r = client.get("/api/v1/water/summary", headers=u_tok, params={"summary_date": str(date.today())})
    assert r.status_code == 200 and r.json()["total_ml"] == 500, f"water summary: {r.status_code} {r.text}"

    # ---------- Weight tracking ----------
    r = client.post("/api/v1/weight/", headers=u_tok, json={"weight_kg": 80.0, "date": str(date.today())})
    assert r.status_code == 201, f"weight create: {r.status_code} {r.text}"
    r = client.post("/api/v1/weight/", headers=u_tok, json={"weight_kg": 78.5, "date": str(date.today())})
    assert r.status_code == 201
    r = client.get("/api/v1/weight/progress", headers=u_tok)
    assert r.status_code == 200, f"weight progress: {r.status_code} {r.text}"
    prog = r.json()
    assert prog["entries_count"] == 2 and prog["change_kg"] == -1.5, f"progress: {prog}"
    print(f"  weight progress: {prog['start_weight_kg']} -> {prog['current_weight_kg']} ({prog['change_kg']} kg)")

    # ---------- Trainer invite flow ----------
    r = client.post("/api/v1/trainer/invite", headers=t_tok, json={"email": u_email, "message": "Let's train!"})
    assert r.status_code == 201, f"invite: {r.status_code} {r.text}"
    conn_id = r.json()["id"]

    # duplicate invite should 400
    r = client.post("/api/v1/trainer/invite", headers=t_tok, json={"email": u_email})
    assert r.status_code == 400, f"duplicate invite: {r.status_code} {r.text}"

    # client sees pending invite
    r = client.get("/api/v1/trainer/pending", headers=u_tok)
    assert r.status_code == 200 and len(r.json()) == 1, f"pending: {r.status_code} {r.text}"

    # trainer (inviter) cannot respond
    r = client.post(f"/api/v1/trainer/connections/{conn_id}/respond", headers=t_tok,
                    json={"action": "accept"})
    assert r.status_code == 403, f"inviter respond should 403: {r.status_code} {r.text}"

    # client accepts
    r = client.post(f"/api/v1/trainer/connections/{conn_id}/respond", headers=u_tok,
                    json={"action": "accept"})
    assert r.status_code == 200 and r.json()["status"] == "accepted", f"accept: {r.status_code} {r.text}"

    # trainer lists clients
    r = client.get("/api/v1/trainer/clients", headers=t_tok)
    assert r.status_code == 200 and len(r.json()) == 1, f"clients: {r.status_code} {r.text}"
    assert r.json()[0]["client_email"] == u_email

    # client lists trainers
    r = client.get("/api/v1/trainer/trainers", headers=u_tok)
    assert r.status_code == 200 and len(r.json()) == 1, f"trainers: {r.status_code} {r.text}"

    # disconnect
    r = client.delete(f"/api/v1/trainer/connections/{conn_id}", headers=u_tok)
    assert r.status_code == 204, f"disconnect: {r.status_code} {r.text}"

    print("SMOKE TEST PASSED")


if __name__ == "__main__":
    try:
        run()
    except AssertionError as e:
        print(f"SMOKE TEST FAILED: {e}")
        sys.exit(1)
