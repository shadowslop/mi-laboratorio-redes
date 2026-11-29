import csv 
import platform
import subprocess
from datetime import datetime
def ping():
 param = '-n' if platform.system().lower() == 'windows' else '-c'

 with open('reporte.csv', 'w', newline='') as csvfile:
   writer = csv.writer(csvfile)
   writer.writerow(["fecha","host","estado","latencia"])
 
   with open( 'ips.txt', 'r') as file:
   
    for line in file:
        host = line.strip()
        if not host:
         continue
        command = ['ping', param, '1', host]
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        fecha=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if result.returncode == 0:
            latencia = result.stdout.split("time=")[1]
            latencia_valor= latencia.split()[0]
            print(f"Ping successful:\n{result.stdout}",
               f"\nhost:{host}")
            print(f"latencia:{latencia_valor}")
            writer.writerow([f"{fecha}",f"{host}","responde",f"{latencia_valor}"])
        else:
         print(f"Ping failed:\n{result.stderr}")
         writer.writerow([f"{fecha}",f"{host}","no responde",""])
ping()