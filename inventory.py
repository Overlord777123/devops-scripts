servers = [
    {"name": "web1", "role": "frontend", "status": "on"},
    {"name": "db1", "role": "database", "status": "on"},
    {"name": "cache1", "role": "cache", "status": "off"},
    {"name": "web2", "role": "frontend", "status": "on"},
]

on_count = 0
off_count = 0

for s in servers:
    print(f"Сервер: {s['name']} | Роль: {s['role']} | Статус: {s['status']}")
    
    if s["status"] == "on":
        on_count += 1
    else:
        off_count += 1

print(f"\nИтого: Включено - {on_count}, Выключено - {off_count}")
EOF
ls
