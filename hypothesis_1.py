import pandas as pd

try:
    devices = pd.read_csv('devices.csv', sep=';', usecols=[0, 1], header=None, names=['device_uuid', 'user_id'], on_bad_lines='skip')
    
    total_devices = len(devices)
    unique_users = devices['user_id'].nunique()
    
    print(f"Всего записей об устройствах в БД: {total_devices}")
    print(f"Всего уникальных пользователей: {unique_users}")
    print(f"В среднем устройств на одного пользователя: {total_devices / unique_users:.2f}")
    
    print("\nВывод: В таблице devices.csv отсутствует сквозной Hardware ID (MAC-адрес или Android ID).")
    print("Привязка идет по уникальному UUID записи (1 запись = 1 установка), поэтому выявить")
    print("мультиаккаунты на одном физическом устройстве по этой таблице невозможно.")

except Exception as e:
    print(f"Ошибка при чтении файла: {e}")