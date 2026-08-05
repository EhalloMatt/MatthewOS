#!/usr/bin/env bash

set -Eeuo pipefail

export DEBIAN_FRONTEND=noninteractive

log() {
    printf '\n[MatthewOS] %s\n' "$1"
}

package_exists() {
    apt-cache show "$1" >/dev/null 2>&1
}

install_packages() {
    local available_packages=()
    local package

    for package in "$@"; do
        if package_exists "$package"; then
            available_packages+=("$package")
        else
            printf '[MatthewOS] Skipping unavailable package: %s\n' "$package"
        fi
    done

    if [ "${#available_packages[@]}" -gt 0 ]; then
        apt-get install -y --no-install-recommends "${available_packages[@]}"
    fi
}

if [ "$(id -u)" -ne 0 ]; then
    echo "This script must be run as root."
    exit 1
fi

log "Updating package information"
apt-get update

log "Installing MatthewOS core applications"
install_packages \
    curl \
    wget \
    git \
    openssh-client \
    python3 \
    python3-pip \
    flatpak \
    timeshift \
    gparted \
    gnome-disk-utility \
    vlc \
    btop \
    htop \
    inxi \
    lm-sensors \
    smartmontools \
    rsync \
    unzip \
    p7zip-full \
    nano \
    mousepad

log "Installing laptop and filesystem support"
install_packages \
    tlp \
    tlp-rdw \
    exfatprogs \
    hfsplus \
    hfsprogs \
    dosfstools \
    ntfs-3g

log "Adding Flathub"
if command -v flatpak >/dev/null 2>&1; then
    flatpak remote-add --if-not-exists \
        flathub \
        https://flathub.org/repo/flathub.flatpakrepo
fi

log "Enabling SSD TRIM"
if systemctl list-unit-files | grep -q '^fstrim.timer'; then
    systemctl enable fstrim.timer
fi

log "Enabling TLP"
if systemctl list-unit-files | grep -q '^tlp.service'; then
    systemctl enable tlp.service
fi

log "Cleaning downloaded package files"
apt-get clean
rm -rf /var/lib/apt/lists/*

log "MatthewOS core installation completed"
