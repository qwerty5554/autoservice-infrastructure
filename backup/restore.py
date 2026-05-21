import os

backup_file = input("Введите имя backup файла: ")

full_path = f"/home/alina_kudusova/autoservice-project/backup/files/{backup_file}"

command = f"cat {full_path} | docker exec -i postgres-db psql -U odoo postgres"

result = os.system(command)

if result == 0:
    print("Restore completed successfully")
else:
    print("Restore failed")
