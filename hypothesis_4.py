import os
import re
import zipfile
import io
from collections import Counter

error_count = 0
link_error_count = 0
os_versions = Counter()
app_versions = Counter()
errors_per_folder = Counter()
processed_files = 0

def analyze_line(line, folder_name):
    global error_count, link_error_count
    
    if "Running on Os." in line:
        os_match = re.search(r'Os\.(\w+); OS version (\d+); App version ([\d\.]+)', line)
        if os_match:
            os_versions[f"{os_match.group(1)} {os_match.group(2)}"] += 1
            app_versions[os_match.group(3)] += 1
            
    if "Status code: 400" in line and "location/link" in line:
        link_error_count += 1
        
    if "[E]" in line and "Network Exception" in line:
        error_count += 1
        errors_per_folder[folder_name] += 1

for root, dirs, files in os.walk('.'):
    folder_name = os.path.basename(root)
    if not folder_name or folder_name == '.':
        folder_name = "Root"
        
    for file in files:
        filepath = os.path.join(root, file)
        
        if file.endswith('.log') or file.endswith('.txt'):
            processed_files += 1
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    for line in f:
                        analyze_line(line, folder_name)
            except Exception:
                pass
                
        elif file.endswith('.zip'):
            try:
                with zipfile.ZipFile(filepath, 'r') as z:
                    for internal_file in z.namelist():
                        if internal_file.endswith('.log') or internal_file.endswith('.txt'):
                            processed_files += 1
                            with z.open(internal_file) as f:
                                text_stream = io.TextIOWrapper(f, encoding='utf-8', errors='ignore')
                                for line in text_stream:
                                    analyze_line(line, folder_name)
            except Exception:
                pass

print(f"Всего обработано файлов (включая ZIP): {processed_files}")
print(f"Обнаружено сетевых исключений (Network Exception): {error_count}")
print(f"Из них ошибки 400 на /location/link: {link_error_count}")

print("\nТоп-10 версий ОС, где возникают ошибки:")
for os_name, count in os_versions.most_common(10):
    print(f"  {os_name}: {count} раз")

print("\nТоп-10 версий приложения:")
for app_name, count in app_versions.most_common(10):
    print(f"  {app_name}: {count} раз")

print("\nТоп-10 папок (пользователей) с наибольшим числом ошибок:")
for folder, count in errors_per_folder.most_common(10):
    print(f"  Папка {folder}: {count} ошибок")