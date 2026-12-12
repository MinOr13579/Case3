import csv
from collections import Counter

total_referrals = 0
referrers = Counter()
total_reward = 0.0

print("Анализ реферальной программы (referral_history.csv)...")

try:
    with open('referral_history.csv', 'r', encoding='utf-8', errors='ignore') as f:
        for row in csv.reader(f, delimiter=';'):
            # На скриншоте 7 колонок: id;referrer_id;referred_id;code;reward;currency;created_at
            if len(row) >= 5:
                referrer_id = row[1]
                
                try:
                    reward = float(row[4])
                except ValueError:
                    reward = 0.0
                
                referrers[referrer_id] += 1
                total_referrals += 1
                total_reward += reward
except FileNotFoundError:
    print("Ошибка: файл referral_history.csv не найден.")
    exit()

print("\n--- РЕЗУЛЬТАТЫ РЕФЕРАЛЬНОЙ ПРОГРАММЫ ---")
print(f"Всего успешных приглашений: {total_referrals}")
print(f"Суммарная выплата бонусов: {total_reward:.2f}")

if total_referrals > 0:
    print(f"Средний бонус за одно приглашение: {total_reward / total_referrals:.2f}")
    print(f"Количество уникальных приглашающих: {len(referrers)}")
    print(f"Среднее число приглашений на одного активного реферера: {total_referrals / len(referrers):.2f}")

print("\nТоп-5 самых активных рефереров (ID -> сколько пригласили):")
for uid, count in referrers.most_common(5):
    print(f"  User {uid}: {count} приглашений")