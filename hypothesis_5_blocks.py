import csv
from collections import Counter

total_bans = 0
unique_users = set()
ban_types = Counter()
ban_reasons = Counter()

print("Анализ блокировок (user_blocks.csv)...")

try:
    with open('user_blocks.csv', 'r', encoding='utf-8', errors='ignore') as f:
        for row in csv.reader(f, delimiter=';'):
            if len(row) >= 6:
                unique_users.add(row[0])
                ban_reasons[row[4]] += 1
                ban_types[row[5]] += 1
                total_bans += 1
except FileNotFoundError:
    print("Ошибка: файл user_blocks.csv не найден.")
    exit()

print("\n--- РЕЗУЛЬТАТЫ БЛОКИРОВОК ---")
print(f"Всего записей о блокировках: {total_bans}")
print(f"Уникальных заблокированных пользователей: {len(unique_users)}")

print("\nТипы блокировок (Временная / Навсегда):")
for b_type, count in ban_types.most_common():
    print(f"  {b_type}: {count}")

print("\nПричины блокировок:")
for reason, count in ban_reasons.most_common():
    print(f"  {reason}: {count}")