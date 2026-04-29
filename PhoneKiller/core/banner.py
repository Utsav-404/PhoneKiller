#!/usr/bin/env python3

import sys
import time
from colorama import init, Fore, Back, Style

init(autoreset=True)

def clear_screen():
    print("\033[2J\033[H", end="")

def slow_print(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

def show_dangerous_form():
    clear_screen()
    
    danger = f"""{Fore.RED}
╔═══════════════════════════════════════════════════════════════════════════════╗
║                                                                               ║
║   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ║
║   ░▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓  ║
║   ▓███████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓███████  ║
║   ██╔═════╝░▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░╚═════██  ║
║   ██║░░░░░░░▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░░░░░██  ║
║   ██║░░█████░▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░█████░░██  ║
║   ██║░░╚═════░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░╚═════░░██  ║
║   ██║░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░██  ║
║   ╚███████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░███████╝  ║
║   ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║                      {Fore.YELLOW}THE PHANTOM OF THE MATRIX{Fore.RED}                         ║
║                                                                               ║
║              {Fore.CYAN}"You think you are the hunter? Think again..."{Fore.RED}                   ║
║                                                                               ║
╠═══════════════════════════════════════════════════════════════════════════════╣
║                                                                               ║
║   {Fore.GREEN}>>> SYSTEM BREACH DETECTED <<<{Fore.RED}                                            ║
║   {Fore.GREEN}>>> YOUR SCREEN IS BEING MONITORED <<<{Fore.RED}                                     ║
║                                                                               ║
╚═══════════════════════════════════════════════════════════════════════════════╝{Fore.WHITE}
"""
    slow_print(danger, 0.01)
    print()
    time.sleep(2)
    
    print(f"{Fore.YELLOW}\n[!] You are about to enter a restricted zone...")
    time.sleep(1)
    print(f"{Fore.YELLOW}[!] This tool can DESTROY target devices permanently...")
    time.sleep(1)
    print(f"{Fore.YELLOW}[!] Use only on YOUR OWN hardware...")
    time.sleep(1)
    
    for i in range(5, 0, -1):
        print(f"\r{Fore.RED}[!] Continuing in {i} seconds...{Fore.WHITE}", end="")
        time.sleep(1)
    print("\n")

def show_main_banner():
    clear_screen()
    
    banner = f"""{Fore.CYAN}
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║    ██████╗ ██╗  ██╗ ██████╗ ███╗   ██╗███████╗██╗  ██╗██╗███████╗║
║    ██╔══██╗██║  ██║██╔═══██╗████╗  ██║██╔════╝██║ ██╔╝██║██╔════╝║
║    ██████╔╝███████║██║   ██║██╔██╗ ██║█████╗  █████╔╝ ██║███████╗║
║    ██╔═══╝ ██╔══██║██║   ██║██║╚██╗██║██╔══╝  ██╔═██╗ ██║╚════██║║
║    ██║     ██║  ██║╚██████╔╝██║ ╚████║███████╗██║  ██╗██║███████║║
║    ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝╚═╝  ╚═╝╚═╝╚══════╝║
║                                                                  ║
║         {Fore.YELLOW}EXTREME HARDWARE VALIDATION FRAMEWORK{Fore.CYAN}                 ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝{Fore.WHITE}
"""
    print(banner)
    print(f"{Fore.MAGENTA}[+] Created by: Utsav Biswas{Fore.WHITE}")
    print(f"{Fore.MAGENTA}[+] GitHub: https://github.com/utsav-404{Fore.WHITE}")
    print(f"{Fore.MAGENTA}[+] GitLab: https://gitlab.com/Utsav_dev{Fore.WHITE}")
    print(f"{Fore.RED}[+] ⚠️  FOR EDUCATIONAL/LAB USE ONLY ⚠️{Fore.WHITE}")
    print()

def loading_animation(text="Initializing", duration=2):
    chars = ["⣾", "⣽", "⣻", "⢿", "⡿", "⣟", "⣯", "⣷"]
    start = time.time()
    i = 0
    while time.time() - start < duration:
        print(f"\r{Fore.GREEN}[*] {text} {chars[i % len(chars)]}{Fore.WHITE}", end="")
        time.sleep(0.1)
        i += 1
    print("\r" + " " * 50 + "\r", end="")