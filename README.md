![DESKWORLD](header.png)

# DESKWORLD · DeskWorld Surface

**Early-stage production — runs.**

DeskWorld is a cozy desktop paper surface. It is one desk: a felt work surface where you spread out papers, file them into bins, books, and shelves, talk to Mira (the desk's little terminal), send papers by mail or fax, and toss things in the trash.

DeskWorld grew out of four separate desks that each ran their own server and wore one fixed color. This release folds them into **one desk with a built-in colorway switcher**, so you pick the look instead of running four copies.

Built by Dani and Grok · ALICE_BOX ([alicebox.io](https://alicebox.io), [dani@alicebox.io](mailto:dani@alicebox.io)), shared as part of [me & grok](https://github.com/meandgrok).

![DeskWorld in the Archivist Green colorway, with the colorway picker in the top bar](screenshot.png)

## Colorways

Use the **colorway** menu in the top bar to change the desk's look. Each colorway pairs a felt with a matching Mira terminal:

| Colorway | Felt | Mira |
| --- | --- | --- |
| Archivist Green | green | phosphor |
| Detective Velvet | velvet red | neon-red |
| Letter Blue | deep blue | electric |
| Key Amber | amber | electric |

Your choice is saved in `~local/colorway.json` and comes back the next time you open the desk. The felt sheets live in `~store/marketplace/desk/dressups/` and the Mira sheets in `~store/marketplace/mira/dressups/`. Any extra desk sheet you add there shows up in the picker too.

## What it does

- **Papers.** Lined, plain, dotted, and letter papers you can write on, drag around the felt, and stack.
- **Bins, books, and shelves.** Drop papers onto a bin, a book, or a shelf to file them. Books open into pages; shelves hold books and boxes.
- **Mira.** Press Ctrl+` to open the Mira terminal under your hand. Try `dress up list` to see the costume sheets, or `dress up lined` to change a paper.
- **Tools.** The bundled tool packages include a fax, stamper, chipper, eraser, karaoke, and inbox.
- **Mail and fax.** Mail moves papers between inboxes. Fax copies a paper out as clean Markdown to a dock listed in `fax-hosts.txt` (the built-in dock is `~local/fax-dock/`).
- **Trash.** A wastebasket on the felt. Emptied papers go to `~local/<user>/~trash/`, off the desk but still on disk.
- **Costume sheets.** Paper, card, envelope, and key faces are named `.dsc` sheets in `~store/marketplace/`.

A small demo desk is included: a welcome paper, a grocery list, weekend plans, a blank paper, a reading bin, a little book, an oak shelf, and the trash can.

## Requirements

- Python 3.9 or newer. The server uses only the standard library.
- Any browser. On Windows, the optional Deck Host window from [ROM DECK](https://github.com/meandgrok/rom-deck-surface) can hold it instead.

## Quick start

Anywhere:

```
python prod/run-standalone.py
```

This starts the desk and opens http://127.0.0.1:43167/ in your browser. Add `--no-browser` to skip opening the browser.

On Windows, you can double-click `prod/run-desktop-browser.bat` instead.

Or run the server directly:

```
cd prod/desk_sys
python server.py
```

Set `POCKET_DESKTOP_PORT` to use another port (default `43167`).

Deck Host window, on Windows: double-click `prod/run-desktop.bat`. It finds the Deck Host from `DESKWORLD_DECK_HOST`, from ROM DECK's `roms/` folder, or from a sibling `rom-deck-surface` folder. Without a Deck Host it says so and suggests the browser launcher.

DeskWorld runs standalone from its own folder. Shared code lives in `desk_core/` and costume sheets in `~store/`, so no shared `.mypi` folder is needed.

## Files

| Path | Role |
| --- | --- |
| `prod/run-standalone.py` | Starts the desk and opens your browser |
| `prod/run-desktop-browser.bat` | Windows launcher, browser only |
| `prod/run-desktop.bat` | Windows launcher, Deck Host window |
| `prod/run-in-deck-host.py` | Finds the Deck Host and opens the desk in it |
| `prod/rom.manifest` | Pocket ROM manifest |
| `prod/desk_sys/server.py` | The desk server (port 43167), including the colorway API |
| `prod/desk_sys/store.py` | Papers, bins, books, shelves, mail, fax, trash |
| `prod/desk_sys/colorway.js` | The top-bar colorway picker |
| `prod/desk_sys/import_enex.py`, `import_crates.py` | Optional command-line importers |
| `desk_core/` | Shared desk code; `hands/` holds the desk's `app.js` and `app.css` |
| `house.txt` | Desk identity: user folder, surface name, port, default felt and Mira |
| `~store/marketplace/` | General store of costume sheets, including the four desk felts |
| `~host/marketplace/` | Bundled tool and chip packages |
| `~local/DESK/` | Your papers, bins, books, shelves, and layout (seeded with the demo desk) |
| `fax-hosts.txt` | Fax destinations |
