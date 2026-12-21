# Apple Temu

A macOS-inspired theme for Linux Mint 22.3 Cinnamon. Includes light and dark styles, original icons and four wallpapers.

[![Apple Temu Light](screenshots/light.svg)](screenshots/light.png)

[![Apple Temu Dark](screenshots/dark.svg)](screenshots/dark-inactive.png)

*Previews combine Cinnamon captures with the included wallpapers. Click for raw screenshots.*

## Install

Run `./apple-temu` for the interactive installer, or use one of these commands without sudo.

| Command | Result |
| --- | --- |
| `./apple-temu light` | Apply light mode |
| `./apple-temu dark --desktop --effects` | Apply dark mode with a top panel, dock and window animations |
| `./apple-temu install` | Install without changing settings |
| `./apple-temu restore` | Restore your previous settings |
| `./apple-temu uninstall` | Restore settings and remove the theme |

Use `--desktop` and `--effects` independently with either mode. Each monitor with a horizontal panel gets a top bar and dock. Both options stay active until you restore settings.

For macOS-style Genie minimization, open **System Settings → Extensions → Download**, install [Magic Lamp Effect](https://cinnamon-spices.linuxmint.com/extensions/view/102), then enable it under **Manage**. `--effects` uses Cinnamon’s built-in animations.

Add `--wallpaper alpine` or `--wallpaper solstice` to either mode for a mountain scene.

Built on Mint-Y Blue. Uses Inter if installed, then Lato or Noto Sans. Apps with custom window frames may look different.

[GPL-3.0-or-later](LICENSE) · Independent project, unaffiliated with Apple or Temu.
