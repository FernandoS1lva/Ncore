# Ncore 1.0

Distro Linux leve e bonita, azul escura, para notebooks com **2 GB de RAM e 64 GB de disco**.
Base: Debian 13 (trixie) + XFCE enxuto + dock Plank, em português do Brasil.

## Como gerar a ISO
Num Debian/Ubuntu (ou VM) com internet e ~15 GB livres:

    ./build.sh

A ISO `ncore-amd64.hybrid.iso` aparece na pasta. Grave em pendrive com Balena Etcher / Ventoy / `dd`.
Para testar antes: `qemu-system-x86_64 -m 2048 -enable-kvm -smp 2 -cdrom ncore-amd64.hybrid.iso`

## O que vem dentro
- Navegador Firefox ESR (limitado a 3 processos), LibreOffice (Writer/Calc/Impress), leitor de PDF, vídeo (mpv), arquivos (Thunar), editor, calculadora, impressão, Bluetooth, Wi-Fi, firewall (gufw), GParted, Timeshift (backups), Flatpak/Flathub
- Instalador gráfico Calamares (ícone "Instalar Ncore" na área de trabalho do modo Live)
- Economia de RAM: zram (zstd), earlyoom, ajustes de swappiness, journal limitado, TLP p/ bateria

## Temas (azul escuro)
| Tema | Visual |
|---|---|
| Ncore-Navy (padrão) | azul escuro clássico |
| Ncore-Ocean | azul petróleo |
| Ncore-Midnight | azul quase preto |

Troque em **Menu > Temas Ncore** ou no terminal: `ncore-tema navy|ocean|midnight`.
Os temas GTK/janelas são gerados no build a partir do Arc-Dark (`usr/local/lib/ncore/build-themes.py`).
Para mudar o tom do azul, edite `hue/sat/light` em `THEMES` nesse arquivo.

## Estrutura
- `auto/config` – parâmetros do live-build (idioma, boot, ISO)
- `config/package-lists/ncore.list.chroot` – programas instalados
- `config/includes.chroot/` – arquivos copiados para o sistema (temas, painel, dock, ajustes)
- `config/hooks/live/` – scripts que rodam durante o build
