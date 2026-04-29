#!/bin/bash

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

clear

echo -e "${RED}"
cat << "EOF"
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ██████╗ ██╗  ██╗ ██████╗ ███╗   ██╗███████╗                ║
║   ██╔══██╗██║  ██║██╔═══██╗████╗  ██║██╔════╝                ║
║   ██████╔╝███████║██║   ██║██╔██╗ ██║█████╗                  ║
║   ██╔═══╝ ██╔══██║██║   ██║██║╚██╗██║██╔══╝                  ║
║   ██║     ██║  ██║╚██████╔╝██║ ╚████║███████╗                ║
║   ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝╚══════╝                ║
║                                                               ║
║              EXTREME HARDWARE TESTING FRAMEWORK               ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

echo -e "${YELLOW}[!] THIS TOOL IS FOR EDUCATIONAL PURPOSES ONLY${NC}"
echo -e "${YELLOW}[!] USE ONLY ON YOUR OWN HARDWARE IN LAB ENVIRONMENT${NC}"
echo ""
echo -e "${BLUE}[*] Created by: Utsav Biswas${NC}"
echo -e "${BLUE}[*] GitHub: https://github.com/utsav-404${NC}"
echo -e "${BLUE}[*] GitLab: https://gitlab.com/Utsav_dev${NC}"
echo ""
echo -e "${GREEN}[?] Do you accept responsibility? Type 'YES' to continue: ${NC}"
read -r confirmation

if [ "$confirmation" != "YES" ]; then
    echo -e "${RED}[!] Exiting... Use responsibly${NC}"
    exit 1
fi

echo -e "${BLUE}[*] Installing dependencies...${NC}"

if command -v pkg &> /dev/null; then
    echo -e "${BLUE}[*] Termux detected${NC}"
    pkg update -y
    pkg install -y python python-pip git wget curl php openssl
elif command -v apt &> /dev/null; then
    echo -e "${BLUE}[*] Kali Linux detected${NC}"
    sudo apt update
    sudo apt install -y python3 python3-pip git wget curl php openssl
fi

pip3 install flask flask-cors requests colorama scapy pillow opencv-python 2>/dev/null

mkdir -p output/captured output/logs payloads/www

chmod +x phonekiller.py

echo -e "${GREEN}[✓] Installation complete!${NC}"
echo -e "${GREEN}[✓] Run: sudo python3 phonekiller.py${NC}"