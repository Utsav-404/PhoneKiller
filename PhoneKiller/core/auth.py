#!/usr/bin/env python3

import time
from colorama import Fore

def verification_check():
    print(f"{Fore.RED}")
    print("╔" + "═" * 60 + "╗")
    print("║" + " " * 15 + "⚠️  FINAL VERIFICATION  ⚠️" + " " * 17 + "║")
    print("╚" + "═" * 60 + "╝")
    print(f"{Fore.WHITE}")
    
    time.sleep(1)
    
    print(f"{Fore.YELLOW}[1] This tool is for testing YOUR OWN hardware only")
    print("[2] Using this on others' devices is ILLEGAL")
    print("[3] You assume ALL responsibility for your actions")
    print("[4] The developer (Utsav Biswas) is NOT liable for misuse")
    print("[5] This will generate a link that can FREEZE target devices")
    print("[6] Captured data includes: camera, contacts, SMS, location")
    print(f"[7] Some devices may be PERMANENTLY BRICKED{Fore.WHITE}")
    
    print()
    print(f"{Fore.RED}[?] Type 'I UNDERSTAND THE RISKS' to continue: {Fore.WHITE}", end="")
    
    confirmation = input()
    
    if confirmation != "I UNDERSTAND THE RISKS":
        print(f"{Fore.RED}[!] Verification failed. Exiting...{Fore.WHITE}")
        return False
    
    print(f"{Fore.GREEN}[✓] Verified. Proceeding...{Fore.WHITE}")
    return True