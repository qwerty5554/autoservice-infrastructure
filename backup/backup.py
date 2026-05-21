import os
from datetime import datetime

backup_dir = "/home/alina_kudusova/autoservice-project/backup/files"

os.makedirs(backup_dir, exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

backup_file = f"{backup_dir}/backup_{timestamp}.sql"

command = f"docker exec postgres-db pg_dump -U odoo postgres > {backup_file}"

result = os.system(command)

if result == 0:
    print("Backup created successfully:")
    print(backup_file)
else:
    print("Backup failed")
