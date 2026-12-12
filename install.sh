#!/bin/bash
set -e
sudo apt update && sudo apt install -y python3-pyqt6 python3-evdev
sudo usermod -aG input "$USER"

mkdir -p "$HOME/.config/right2click_launcher" "$HOME/.config/autostart"
cp my_launcher.py "$HOME/.config/right2click_launcher/"

cat << INNER > "$HOME/.config/autostart/right2click-launcher.desktop"
[Desktop Entry]
Type=Application
Name=Right2Click Launcher
Exec=/bin/sh -c "sleep 3 && /usr/bin/python3 $HOME/.config/right2click_launcher/my_launcher.py"
Icon=utilities-terminal
Terminal=false
INNER

echo "完了！KWinルール設定後、PCを再起動すると有効になります。"
