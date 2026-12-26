# Toggle for Slop Sans (unofficial)

A Firefox and Zen extension that switches every site to [Slop Sans](https://github.com/context-dot-dev/slopsans) and back. Click the toolbar button or press Alt+Shift+S.

A daily GitHub Action checks for a new font, validates it, and submits a new version to addons.mozilla.org. It needs two repository secrets, `AMO_JWT_ISSUER` and `AMO_JWT_SECRET`, from https://addons.mozilla.org/developers/addon/api/key/. To publish a code change, run the workflow by hand with **publish** ticked.

## Credits

Slop Sans by [Context.dev](https://context.dev), based on [Inter](https://github.com/rsms/inter), under the [SIL Open Font License](src/OFL.txt). Built with [DualDet-v3-9B](https://huggingface.co/ecogpt/dualdet-v3-9b) by [EcoGPT](https://ecogpt.com) ([license](src/EcoGPT-LICENSE.txt)). Not affiliated with any of them. The extension's own code is MIT.
