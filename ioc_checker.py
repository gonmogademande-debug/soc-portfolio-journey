#!/usr/bin/env python3
import ipaddress
import sys

def check_ip(ip_str):
    try:
        ip = ipaddress.ip_address(ip_str)
        if ip.is_private:
            return f"[-] L'adresse {ip_str} est une adresse PRIVÉE (réseau local)."
        elif ip.is_loopback:
            return f"[-] L'adresse {ip_str} est une adresse de LOOPBACK (localhost)."
        else:
            return f"[+] L'adresse {ip_str} est une adresse PUBLIQUE (exposée sur Internet)."
    except ValueError:
        return f"[!] Erreur : '{ip_str}' n'est pas une adresse IP valide."

if __name__ == "__main__":
    print("="*50)
    print("   IOC Checker - Vérificateur d'adresse IP   ")
    print("="*50)
    
    if len(sys.argv) > 1:
        ip_to_check = sys.argv[1]
        print(check_ip(ip_to_check))
    else:
        print("Usage: python3 ioc_checker.py <adresse_ip>")
        print("Exemple: python3 ioc_checker.py 192.168.1.1")

