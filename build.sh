#!/bin/bash
# Gera a ISO da Ncore. Rode em Debian/Ubuntu (ou VM), com internet e ~15 GB livres.
set -e
cd "$(dirname "$0")"
[ "$EUID" -eq 0 ] || exec sudo "$0" "$@"
apt-get update
apt-get install -y live-build debootstrap squashfs-tools xorriso mtools dosfstools \
  grub-pc-bin grub-efi-amd64-bin isolinux syslinux-common rsync
lb clean || true
lb config
lb build 2>&1 | tee build.log
echo; ls -lh ./*.iso
