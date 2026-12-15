# Free Games Finder

A desktop application that displays currently free games from Epic Games and Steam and lets you open each game's store page.

## Features

- Lists games currently offered for free on Epic Games
- Lists free and discounted games found on Steam
- Opens the selected store page in your default browser
- Shows a clear message when no games are available or data cannot be fetched

## Requirements

- Python 3 with Tkinter
- An internet connection

On Debian/Ubuntu-based Linux distributions, install Tkinter if it is not already available:

```bash
sudo apt install python3-tk
```

The application uses only the Python standard library.

## Run

```bash
python3 free_games.py
```

## Data Sources

The application reads public storefront information from:

- Epic Games Store promotions API
- Steam search results

Store availability and promotions may change. The application does not claim or purchase games automatically.

## Legal and Licensing

This project is not affiliated with, endorsed by, or sponsored by Epic Games or Valve.

The application's source code is licensed under the MIT License. See the [LICENSE](LICENSE) file for the full terms.

Epic Games, Steam, their logos, game titles, artwork, and other content belong to their respective owners. Do not copy or redistribute proprietary content. Users and contributors should also review the relevant storefront terms and API usage policies.

## Contributing

Contributions are welcome. Keep requests respectful of Epic Games and Steam services, do not automate purchases or claims, and do not distribute account credentials or proprietary assets.
