Гипотеза 1. Мультиаккаунты (Фрод)
Файлы для работы: hypothesis_1.py, devices.csv, users.csv, external_accounts.csv.
Запуск: python hypothesis_1.py

Гипотеза 2. Лимиты трафика и реклама
Файлы для работы: hypothesis_2.py, adv_view_history.csv, все файлы user_connection_logs_*.csv.
Запуск: python hypothesis_2.py
(Скрипт автоматически находит и считывает все логи подключений в папке).

Гипотеза 3. Конверсия из бесплатного тарифа
Файлы для работы: hypothesis_3.py, orders.csv, subscribe.csv.
Запуск: python hypothesis_3.py

Гипотеза 4. Анализ ошибок в логах (Инциденты)
Файлы для работы: hypothesis_4.py, папки с логами и ZIP-архивы.
Где запускать: Скрипт должен лежать внутри папки logs (рядом с папками 291, 110935 и т.д.).
Запуск: python hypothesis_4.py
(Скрипт умеет распаковывать ZIP-архивы в оперативной памяти и собирает статистику по всем логам).

Гипотеза 5. Блокировки пользователей
Файлы для работы: hypothesis_5_blocks.py, user_blocks.csv.
Запуск: python hypothesis_5_blocks.py

Гипотеза 6. Эффективность реферальной программы
Файлы для работы: hypothesis_6_referrals.py, referral_history.csv.
Запуск: python hypothesis_6_referrals.py

Гипотеза 7. Потери выручки на платежах
Файлы для работы: hypothesis_7_transactions.py, transactions.csv.
Запуск: python hypothesis_7_transactions.py
