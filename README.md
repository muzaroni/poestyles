# Path of Exile themes for Stylus

Two dark themes for Path of Exile: **Better Trading Compact Dark** styles the Better Trading extension panel, and **PoE Trade Compact Dark** styles the official trade website.

## Before and after

| Without the themes | With the themes |
| --- | --- |
| ![Path of Exile trade page without the themes](before.png) | ![Path of Exile trade page with the themes](after.png) |

## Install the PoE trade website theme

1. Install the [Stylus browser extension](https://github.com/openstyles/stylus).
2. Open [PoE Trade Compact Dark](https://raw.githubusercontent.com/muzaroni/poestyles/master/poe-trade-compact.user.css).
3. On the Stylus page, choose **Install style** and leave **Check for updates** enabled.

## Install the Better Trading extension theme

This theme needs the [Better Trading extension](https://github.com/Vali-98/better-trading), Stylus, and Tampermonkey.

1. Install the [Better Trading Stylus Bridge](https://raw.githubusercontent.com/muzaroni/poestyles/master/better-trading-stylus-bridge.user.js) in Tampermonkey.
2. Open [Better Trading Compact Dark](https://raw.githubusercontent.com/muzaroni/poestyles/master/better-trading-compact.user.css).
3. On the Stylus page, choose **Install style** and leave **Check for updates** enabled.
4. Reload the Path of Exile trade page.

The bridge lets Stylus theme the extension's panel. On `pathofexile2.com/trade/`, the panel theme requires a version of Better Trading that loads the panel on that domain. Both themes are optional and can be managed or removed in their respective extensions.

## Better Trading settings

Install `better-trading-compact.user.css` as **UserCSS**, then click the gear next to **Better Trading Compact Dark** in the Stylus popup or manager. The menu includes sidebar transparency, text and accent colors, bookmark and folder backgrounds, button colors, a font dropdown (bundled JetBrains Mono, Reddit Sans, Inter, Reddit Mono), and text size. The muted defaults remain unchanged. Fonts are embedded under the SIL Open Font License; licenses are in `assets/`.

For a local copy, enable **New style as UserCSS** in Stylus, create a style, paste the complete `.user.css` source including its metadata, and save. Disable any older JSON-imported copy to avoid duplicate styles. Keep the companion bridge enabled; it supports these settings without an update. Settings apply to Better Trading independently of the PoE website theme. Use Stylus's reset control to restore defaults.

## Manual Stylus import

The `.stylus.json` files are backups for **Stylus → Manage → Backup → Import**. These are fixed presets without the UserCSS settings menu. Styles installed from these backup files do not use the hosted UserCSS update links; install from the links above to receive updates through Stylus.

## Project files

The `.user.css` files are the editable sources. `scripts/build-stylus-json.mjs` regenerates the import backups from those sources. The Better Trading bridge is distributed as a Tampermonkey userscript.

For local testing, run `python scripts/serve-poe1-local.py`. The loopback server provides separate [PoE 1](http://127.0.0.1:8765/poe1-compact-local.user.css) and [PoE 2](http://127.0.0.1:8765/poe2-compact-local.user.css) Stylus installers and a [local bridge](http://127.0.0.1:8765/poe1-bridge-local.user.js) for both sites. Keep the Stylus installer tab open with **Live reload** enabled. Reload the trade page after editing the bridge. Disable the corresponding published entries while testing the local copies.
