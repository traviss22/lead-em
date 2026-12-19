# Contributing to Lead ’Em

Thanks for helping out.

## Reporting a bug
Open an issue and include:
- The hunt, and what you did right before it went wrong
- The computer's browser, and the phone model and browser
- Whether the phone said "Linked" (and the delay in ms) when it happened

## Making a change
1. Fork the repo and make a branch.
2. Edit the files in `src/` (never the built files in `docs/` by hand).
3. Run `python3 build.py` and test with a real phone: open `docs/index.html` from an https host (GitHub Pages on your fork works) and play the hunt you changed.
4. Open a pull request saying what changed and why.

## Ground rules
- Keep it phone-first: anything new has to work with tilt-to-aim and tap-to-shoot.
- No new outside files the game has to download at play time. It should stay one file.
- Don't add images, sounds, fonts or names copied from other games or brands.
- Don't add tracking or analytics.
- By submitting a pull request, you agree your change is released under the project's MIT License.
