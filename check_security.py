import os
import platform
import subprocess

def check_linux_security():
    print("[*] Verificando seguridad en Linux...")
    # Verifica si el firewall UFW está activo
    # LC_ALL=C fuerza la salida en inglés, sea cual sea el idioma del sistema
    try:
        result = subprocess.run(
            ["ufw", "status"], capture_output=True, text=True,
            env={**os.environ, "LC_ALL": "C"},
        )
    except FileNotFoundError:
        print("[!] Firewall UFW: NO INSTALADO - Riesgo detectado")
        return

    if result.returncode != 0:
        print("[?] Firewall UFW: no se pudo comprobar. Ejecuta el script con sudo")
    elif "Status: active" in result.stdout:
        print("[+] Firewall UFW: ACTIVO")
    else:
        print("[!] Firewall UFW: INACTIVO - Riesgo detectado")

def check_windows_security():
    print("[*] Verificando seguridad en Windows...")
    # Verifica si el servicio de Windows Defender está corriendo
    status = os.popen('sc query WinDefend').read()
    if "RUNNING" in status:
        print("[+] Windows Defender: EJECUTÁNDOSE")
  
if __name__ == "__main__":
    system = platform.system()
    if system == "Linux":
        check_linux_security()
    elif system == "Windows":
        check_windows_security()
