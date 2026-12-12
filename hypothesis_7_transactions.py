import csv
from collections import Counter

total_transactions = 0
status_counts = Counter()
failed_amount = 0.0
success_amount = 0.0

print("Анализ транзакций (transactions.csv)...")

try:
    with open('transactions.csv', 'r', encoding='utf-8', errors='ignore') as f:
        for row in csv.reader(f, delimiter=';'):
            if len(row) >= 5:
                try:
                    amount = float(row[2]) 
                except ValueError:
                    amount = 0.0
                    
                status = row[4].strip('" ').lower()
                status_counts[status] += 1
                total_transactions += 1
                
                if status == 'failed':
                    failed_amount += amount
                elif status in ['paid', 'success']:
                    success_amount += amount

except FileNotFoundError:
    print("Ошибка: файл transactions.csv не найден.")
    exit()

print("\n--- РЕЗУЛЬТАТЫ ТРАНЗАКЦИЙ ---")
print(f"Всего попыток оплаты: {total_transactions}")
print("\nСтатусы транзакций:")
for status, count in status_counts.most_common():
    percent = (count / total_transactions) * 100
    print(f"  {status}: {count} ({percent:.1f}%)")

print(f"\nСумма успешных платежей: {success_amount:.2f} руб.")
print(f"Сумма ПОТЕРЯННЫХ средств (из-за ошибок): {failed_amount:.2f} руб.")