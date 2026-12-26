<div align="center">

<img src="store/icon-128.png" width="96" alt="A grey letter S with a red squiggle under it">

# Toggle for Slop Sans

Switch every site to [Slop Sans](https://github.com/context-dot-dev/slopsans), the font that underlines AI clichés, and back with one click.

For Firefox and Zen. Unofficial.

</div>

## Use

- Click the **S** button in the toolbar, or press `Alt+Shift+S` (`Option+Shift+S` on Mac).
- A red squiggle on the button means the font is on.
- Open tabs change right away, and your choice is remembered.

Only English clichés are underlined. Code blocks and common icon fonts keep their own typeface. The extension collects no data.

## Install

The extension has been submitted to Mozilla. Once it is approved, you can install it from [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/toggle-for-slop-sans-unofficia/).

## Automatic updates

A daily [GitHub Action](.github/workflows/release.yml) checks for a new version of the font. When the font changes, the action validates it and submits a new version of the extension to Mozilla.

<details>
<summary>For maintainers</summary>

The action needs two repository secrets, `AMO_JWT_ISSUER` and `AMO_JWT_SECRET`, from the [Mozilla API keys page](https://addons.mozilla.org/developers/addon/api/key/).

To publish a code change, run the workflow by hand with **publish** ticked.

</details>

## Credits

- [Slop Sans](https://github.com/context-dot-dev/slopsans) by [Context.dev](https://context.dev), based on [Inter](https://github.com/rsms/inter), under the [SIL Open Font License](src/OFL.txt).
- Built with [DualDet-v3-9B](https://huggingface.co/ecogpt/dualdet-v3-9b) by [EcoGPT](https://ecogpt.com) ([license](src/EcoGPT-LICENSE.txt)).

This project is not affiliated with any of them. The extension's own code is under the [MIT License](LICENSE).
