import psutil

def check_health():
    disk_percent = psutil.disk_usage('/').percent
    cpu_percent = psutil.cpu_percent(interval=1)
    
    print(f"Диск: {disk_percent}% | CPU: {cpu_percent}%")
    
    if disk_percent > 80:
        return "ALERT: Диск переполнен!"
    elif cpu_percent > 90:
        return "ALERT: Процессор кипит!"
    else:
        return "OK: Сервер здоров"

result = check_health()
print(result)
