import requests

url = "http://127.0.0.1:8000/todos/"
for i in range(1001, 1000000):
    data = {
        "title": f"Todo {i}",
        "description": f"Desc for todo {i}",
        "completed": False,
        "price": i * 10
    }
    r = requests.post(url, json=data)
    if r.status_code in [200, 201]:  # ✅ accept both 200 and 201
        print(f"✅ Inserted {i}")
    else:
        print(f"❌ Failed at {i}: {r.text}")

print("🎉 Done pushing 1000 todos")
