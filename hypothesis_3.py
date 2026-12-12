import csv
from datetime import datetime
from collections import defaultdict

first_payment = {}
first_sub = {}

print("Анализ оплат (orders.csv)...")
try:
    with open('orders.csv', 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) >= 6:
                user_id = row[1]
                status = row[4].strip('" ').lower()
                date_str = row[5].strip('"')
                
                if status == 'paid':
                    try:
                        dt = datetime.strptime(date_str[:19], '%Y-%m-%d %H:%M:%S')
                        if user_id not in first_payment or dt < first_payment[user_id]:
                            first_payment[user_id] = dt
                    except ValueError:
                        pass
except FileNotFoundError:
    print("Файл orders.csv не найден!")
    exit()

print("Анализ подписок (subscribe.csv)...")
try:
    with open('subscribe.csv', 'r', encoding='utf-8', errors='ignore') as f:
        reader = csv.reader(f, delimiter=';')
        for row in reader:
            if len(row) >= 4:
                user_id = row[1]
                # В твоем файле subscribe.csv 4-я колонка (индекс 3) - это start_at
                date_str = row[3].strip('"')
                
                try:
                    dt = datetime.strptime(date_str[:19], '%Y-%m-%d %H:%M:%S')
                    if user_id not in first_sub or dt < first_sub[user_id]:
                        first_sub[user_id] = dt
                except ValueError:
                    pass
except FileNotFoundError:
    print("Файл subscribe.csv не найден!")
    exit()

# Считаем разницу в днях
days_diff = []
instant_buyers = 0
total_paid = len(first_payment)

for uid, pay_date in first_payment.items():
    if uid in first_sub:
        sub_date = first_sub[uid]
        diff = (pay_date - sub_date).days
        if diff < 0:
            diff = 0
        days_diff.append(diff)
        
        if diff == 0:
            instant_buyers += 1

print("\n--- РЕЗУЛЬТАТЫ ---")
print(f"Всего пользователей с оплатой: {total_paid}")

if len(days_diff) > 0:
    avg_days = sum(days_diff) / len(days_diff)
    print(f"Среднее время от первой подписки (триала) до оплаты: {avg_days:.1f} дней")
    print(f"Купили в день регистрации (0 дней): {instant_buyers} чел. ({(instant_buyers/len(days_diff))*100:.1f}%)")
    
    # Распределение
    under_7 = sum(1 for d in days_diff if d <= 7)
    under_30 = sum(1 for d in days_diff if 7 < d <= 30)
    over_30 = sum(1 for d in days_diff if d > 30)
    
    print("\nРаспределение по времени:")
    print(f"  До 7 дней (сразу после триала): {under_7} чел.")
    print(f"  От 8 до 30 дней: {under_30} чел.")
    print(f"  Более 30 дней (долго сидели на бесплатном): {over_30} чел.")