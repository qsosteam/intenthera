# Intenthera logo

The owner selected **07A — Cleaner corner** on 20 October 2026. The editable artwork preserves its rounded navy outer band, teal inner shapes and staggered ends. The lowercase wordmark uses a system sans-serif fallback; it is not an exact font extraction from the generated concept.

![Intenthera logo, light background](../assets/brand/intenthera-lockup.svg)
![Intenthera logo, dark background](../assets/brand/intenthera-lockup-dark.svg)

## Files

- [Symbol — transparent SVG](../kit/runtime/branding/intenthera-mark.svg)
- [Light symbol — transparent SVG](../kit/runtime/branding/intenthera-mark-light.svg)
- [Plugin icon — 512 px PNG](../kit/runtime/branding/intenthera-icon.png)
- [Dark-background icon — 512 px PNG](../kit/runtime/branding/intenthera-icon-dark.png)
- [Light lockup](../assets/brand/intenthera-lockup.svg) · [Dark lockup](../assets/brand/intenthera-lockup-dark.svg)

Use the symbol without text at small sizes. Keep clear space around it and preserve its proportions. The standard colours are navy `#182D39`, teal `#216C61` and ivory `#FAF8F2`. The dark variant uses ivory and light teal `#71C9B9` on navy.

## Plugin display

The Codex manifest sets `interface.logo` and `interface.composerIcon`. The Claude manifest sets `icon`, a documented directory-listing image field. Both reference the packaged PNG, with an ivory background so the mark is visible in light and dark interfaces. Claude Code itself does not render this listing field at runtime; display in a particular Claude app upload is host-dependent and must be checked after updating. [Codex manifest guidance](https://developers.openai.com/plugins/build/plugins) · [Claude manifest guidance](https://code.claude.com/docs/en/plugins-reference)

Artwork lives under `kit/runtime/branding/` so the existing setup engine inventories and hashes it without changing its accepted path rules. Changing an icon or manifest changes the **full plugin fingerprint**. Existing project bindings still require the [reviewed migration](migration.md); never edit a receipt or exclude artwork from the fingerprint to make an update pass.

Publishing these files does **not** update an installed Codex, Claude Code or Claude app plugin. This branding publication deliberately leaves installed copies and project settings unchanged. Update the plugin separately when ready, then approve any affected project migration. No installed-app rendering is claimed by this source publication. The plugin remains **0.3.0-dev, under testing**.
