import os

yay = ["gamemode", "vlc", "obs-studio", "zen-browser", "steam", "vesktop-bin", "zed", "mesa", "vulkan-radeon", "vulkan-icd-loader", "mesa", "lib32-mesa", "vulkan-radeon", "lib32-vulkan-radeon", "vulkan-icd-loader", "lib32-vulkan-icd-loader", "cinnamon", "sddm", "lib32-gamemode"]
start_pacman = ["reflector", "rsync", "curl"]

os.system("sudo pacman -S --needed base-devel git --noconfirm")
# git clone https://aur.archlinux.org/yay.git

os.system("sudo reflector --verbose --country 'Russia' -l 30 --sort rate --save /etc/pacman.d/mirrorlist")
st = "yay -Sy --noconfirm "
for i in yay:
    st += i + " "

os.system(st)
os.system("sudo systemctl enable sddm")
