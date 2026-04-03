# MTG Divider Label Generator

Generate printable divider labels for Magic: The Gathering sets, complete with set symbols, mana/category icons, set name, and release date.

Designed for use with label printers like the Brother QL-700, but works for generating images for any printing workflow.

---

## ✨ Features

* Automatically fetches set data from Scryfall
* Includes:

  * Set symbol
  * Mana/category icons (White, Blue, Black, Red, Green, etc.)
  * Set code
  * Full set name
  * Release date
* Outputs high-resolution PNG labels
* Optimized dimensions for physical divider cards
* Batch generates labels for all categories in one run

---

## 📦 Requirements

* Python **3.11.x**
* System dependency: **Cairo** (required for SVG rendering)

### Install system dependencies

#### Ubuntu / Debian

```bash
sudo apt install libcairo2 libffi-dev
```

#### macOS (Homebrew)

```bash
brew install cairo
```

#### Arch Linux

```bash
sudo pacman -S cairo libffi
```

---

## 🚀 Setup

### 1. Clone the repo

```bash
git clone https://github.com/your-username/mtg-divider-generator.git
cd mtg-divider-generator
```

### 2. Create a virtual environment

```bash
python3.11 -m venv .venv
```

### 3. Activate it

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the script:

```bash
python mtg_dividers.py
```

You’ll be prompted to enter a set code:

```
Enter MTG set code (e.g. DMU, NEO, KHM):
```

Example:

```
DMU
```

---

## 📁 Output

* Labels are saved in the `labels/` folder
* One PNG file per category, e.g.:

```
labels/
├── DMU_White.png
├── DMU_Blue.png
├── DMU_Black.png
...
```

---

## 🖨️ Printing

The script includes automatic printing via:

* `lp` command
* Printer: `Brother_QL-700`

If you don’t want automatic printing, you can comment out or remove the `subprocess.run(...)` section at the bottom of the script.

---

## 🧩 Customisation

You can easily tweak:

* Label size:

  * `WIDTH` and `HEIGHT` constants
* Fonts:

  * Update font paths if needed
* Categories:

  * Edit the `CATEGORIES` dictionary to add/remove icons

---

## 🔧 Troubleshooting

### Cairo errors

If you see errors related to Cairo or SVG rendering, make sure system dependencies are installed correctly.

### Font issues

If the script fails to load fonts:

* Update the font paths in the script to match your system

---

## 📚 Data Source

Set data and symbols are provided by the amazing
[Scryfall API](https://scryfall.com/docs/api)

---

## ❤️ Credits

* Mana symbols: https://github.com/andrewgioia/mana
* Card data: https://scryfall.com

---
## 📄 License
This project is licensed under the GNU GPL v3 License.

This means:
- You can use, modify, and share this project freely
- Any forks or derivative works must also be open source
- Attribution is required
