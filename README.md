# Pulsemeeter

A frontend to ease the use of pulseaudio's routing capabilities, much like voicemeeter's workflow

> [!NOTE]
> **This is a personal fork of [theRealCarneiro/pulsemeeter](https://github.com/theRealCarneiro/pulsemeeter).**
> The changes in this fork are built with the help of AI (Claude by Anthropic) and are reviewed and tested by me before they are merged.
> For the official version, bug reports and support, please use the [original repository](https://github.com/theRealCarneiro/pulsemeeter).

## Changes in this fork
- **Reload button:** a new button in the top right corner (or press <kbd>F5</kbd>) rescans all audio devices, recreates missing virtual devices, refreshes the app list and reconnects every route, so you no longer have to restart Pulsemeeter.
- **Dark Relic theme:** a dark theme with gold frames and cyan highlights. Select it in the settings menu under *Theme* and press *Apply*. Choose *System* to go back to your desktop's GTK theme.
- **Language setting:** pick the interface language in the settings menu under *Language* (System, English, Deutsch, Español, Eesti, Português (Brasil)). The change takes effect after restarting Pulsemeeter.

## Installing this fork

### 1. Remove other Pulsemeeter installations
If you installed Pulsemeeter from the AUR, pip or another package manager, remove it first so the two versions do not get mixed up:
```sh
sudo pacman -R pulsemeeter
```
Your configuration in `~/.config/pulsemeeter` is kept.

### 2. Install the dependencies
Arch / EndeavourOS / Manjaro:
```sh
sudo pacman -S --needed git make python python-pip python-pydantic python-gobject gtk4 pipewire-pulse
```
Debian / Ubuntu:
```sh
sudo apt install git make python3 python3-pip python3-pydantic python3-gi gir1.2-gtk-4.0 pipewire-pulse
```
Fedora:
```sh
sudo dnf install git make python3 python3-pip python3-pydantic python3-gobject gtk4 pipewire-pulseaudio
```

### 3. Build and install
```sh
git clone https://github.com/IceHades/pulsemeeter.git
cd pulsemeeter
sudo make install
```
This installs Pulsemeeter to `/usr/local`. Start it from your application menu or by running `pulsemeeter`.

### Updating
```sh
cd pulsemeeter
git pull
sudo make install
```

### Uninstalling
```sh
cd pulsemeeter
sudo make uninstall
```

[![translated](https://hosted.weblate.org/widget/pulsemeeter/pulsemeeter/svg-badge.svg)](https://hosted.weblate.org/projects/pulsemeeter/pulsemeeter/)
[![pypi](https://img.shields.io/pypi/v/pulsemeeter)](https://pypi.org/project/pulsemeeter/)
[![AUR](https://img.shields.io/aur/version/pulsemeeter?label=AUR-stable&color=cyan)](https://aur.archlinux.org/packages/pulsemeeter/)
[![AUR](https://img.shields.io/aur/version/pulsemeeter-git?label=AUR-git&color=red)](https://aur.archlinux.org/packages/pulsemeeter-git/)
[![Discord](https://img.shields.io/badge/chat-Discord-lightgrey)](https://discord.gg/ekWt9NuEWv)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![Donate](https://img.shields.io/badge/donate-PayPal-green.svg)](https://www.paypal.com/donate/?hosted_button_id=6DSVJ3V3RCVT8)
[![Donate](https://img.shields.io/badge/donate-Patreon-yellow.svg)](https://www.patreon.com/theRealCarneiro)

### Wiki: \[[Installation](https://github.com/theRealCarneiro/pulsemeeter/wiki/Installation)\] \[[How to use](https://github.com/theRealCarneiro/pulsemeeter/wiki/How-to-use)\]

![](https://github.com/user-attachments/assets/19e06982-6c91-4c13-97c0-8b3b8ab173c5)

<!--(This screenshot was taken while using ant dracula gtk theme, it will use your theme)-->

# Features
- Create virtual inputs and outputs
- Route audio from input devices to output devices, either hardware or virtual
- Volume and mute control
- Channel layout for virtual devices (mono, stereo, etc.)
- Port selection for hardware devices (choose which channels of a hardware device should be active)
- Custom port-to-port connection mapping

# Installation
Please visit the [wiki](https://github.com/theRealCarneiro/pulsemeeter/wiki/Installation) for in depth information on how to install.

# Discord Server
If you want to get updates about new features, patches or leave some sugestions, join our [discord server](https://discord.gg/ekWt9NuEWv)
