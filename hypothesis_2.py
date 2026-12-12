import csv
import glob
from datetime import datetime
from collections import defaultdict

adv_users = set()
user_daily_connections = defaultdict(int)
user_total_connections = defaultdict(int)

print("Читаю историю просмотров рекламы (adv_view_history.csv)...")
try:
    with open('adv_view_history.csv', 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) >= 2:
                adv_users.add(row[1])
except FileNotFoundError:
    print("Файл adv_view_history.csv не найден!")
    exit()

# Находим все файлы с логами подключений
log_files = glob.glob('user_connection_logs_*.csv')
print(f"Найдено файлов с логами подключений: {len(log_files)}")

for file_name in log_files:
    print(f"Читаю {file_name}...")
    try:
        with open(file_name, 'r', encoding='utf-8', errors='ignore') as f:
            reader = csv.reader(f, delimiter=';')
            for row in reader:
                if len(row) >= 5:
                    user_id = row[1]
                    timestamp_str = row[4]
                    
                    try:
                        dt = datetime.strptime(timestamp_str[:10], '%Y-%m-%d')
                        date_str = dt.strftime('%Y-%m-%d')
                        
                        user_daily_connections[(user_id, date_str)] += 1
                        user_total_connections[user_id] += 1
                    except ValueError:
                        continue
    except Exception as e:
        print(f"Ошибка при чтении {file_name}: {e}")

# Считаем статистику
adv_users_total_conns = []
non_adv_users_total_conns = []

for user_id, total_conns in user_total_connections.items():
    if user_id in adv_users:
        adv_users_total_conns.append(total_conns)
    else:
        non_adv_users_total_conns.append(total_conns)

print("\n--- РЕЗУЛЬТАТЫ ---")
print(f"Всего уникальных пользователей в логах: {len(user_total_connections)}")
print(f"Из них смотрели рекламу: {len(adv_users)}")

if len(adv_users_total_conns) > 0:
    avg_adv = sum(adv_users_total_conns) / len(adv_users_total_conns)
    print(f"\nСреднее число подключений за ВЕСЬ ПЕРИОД у тех, кто СМОТРИТ рекламу: {avg_adv:.1f}")

if len(non_adv_users_total_conns) > 0:
    avg_non = sum(non_adv_users_total_conns) / len(non_adv_users_total_conns)
    print(f"Среднее число подключений за ВЕСЬ ПЕРИОД у тех, кто НЕ СМОТРИТ рекламу: {avg_non:.1f}")

# Дневная статистика
adv_daily = [count for (uid, date), count in user_daily_connections.items() if uid in adv_users]
non_adv_daily = [count for (uid, date), count in user_daily_connections.items() if uid not in adv_users]

if adv_daily:
    print(f"\nСреднее число подключений В ДЕНЬ (смотрящие рекламу): {sum(adv_daily) / len(adv_daily):.1f}")
if non_adv_daily:
    print(f"Среднее число подключений В ДЕНЬ (не смотрящие): {sum(non_adv_daily) / len(non_adv_daily):.1f}")