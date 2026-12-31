# Fourier Sudoku website

The page for playing Fourier Sudoku, at <https://vniraj.github.io/fouriersudoku/>.
Built with [Hugo](https://gohugo.io/) and the
[hugo-bearblog](https://github.com/janraasch/hugo-bearblog) theme. The game's code is in
[FourierSudokuCode](https://github.com/vniraj/FourierSudokuCode).

## Run locally

```sh
git submodule update --init
hugo server
```

## Where to edit

| What | File |
|---|---|
| Page text | `content/_index.md` |
| Title, description, menu | `hugo.toml` |
| Game player | `layouts/shortcodes/game.html` |
| Styling | `layouts/partials/custom_head.html` |

## Update the game

Make a WebGL build in Unity, then run:

```sh
python update_game.py path/to/webgl_build
```

## Deploy

Pushing to `main` publishes the site through GitHub Actions
(Settings > Pages > Source: GitHub Actions).
