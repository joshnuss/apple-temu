# Apple Temu

A macOS-inspired theme for Linux Mint 22.3 Cinnamon, built on Mint-Y Blue.

[![Light preview](screenshots/light.svg)](screenshots/light.svg)
[![Dark preview](screenshots/dark.svg)](screenshots/dark.svg)

*Previews show Plank with its Transparent theme and the included wallpapers.*

## Install

Run `./apple-temu` from the project folder or choose a command below. No sudo needed.

| Command | Result |
| --- | --- |
| `./apple-temu light` | Light mode |
| `./apple-temu dark --desktop --effects` | Dark mode with a top panel, dock and animations |
| `./apple-temu light --desktop --compact` | Shorter title bars and panels that hide when windows overlap |
| `./apple-temu light --plank` | Start Plank and hide Cinnamon’s bottom docks |
| `./apple-temu light --ulauncher` | Spotlight-style search in Ulauncher 5. Restart Ulauncher once. |
| `./apple-temu install` | Install without changing settings |
| `./apple-temu restore` | Restore previous settings |
| `./apple-temu uninstall` | Restore settings and remove the theme |

Options work with either mode. Use `--no-compact` to return to regular spacing. Apps with custom title bars may look different.

Both modes style Cinnamon’s lock screen. For the separate, system-wide Slick Greeter login screen, run `sudo ./tools/sign-in apply` to center the panel and use Nocturne. Run `sudo ./tools/sign-in restore` to restore the saved greeter settings. Changes take effect at the next sign-in.

On X11, install Plank with `sudo apt install plank`. Add `plank` to Startup Applications to run it at login. To switch back, quit Plank and use `--desktop`.

For Genie minimization, install [Magic Lamp Effect](https://cinnamon-spices.linuxmint.com/extensions/view/102) under **System Settings → Extensions → Download** and enable it under **Manage**. `--effects` uses Cinnamon’s built-in animations.

Choose a wallpaper with `--wallpaper alpine`, `solstice`, `bloom` or `nocturne`. Fonts use Inter, then Lato or Noto Sans.

[GPL-3.0-or-later](LICENSE) · Independent project, unaffiliated with Apple or Temu.
