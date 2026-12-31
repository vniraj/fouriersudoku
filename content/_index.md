+++
title = "Play"
+++

A puzzle game about repeating patterns. Fill the grid with yellow and blue so that every
row and column repeats with the period shown beside it.

{{< game >}}

### How to play

- Tap a cell to turn it yellow, tap again for blue, and once more to clear it.
- The number beside each row and column is its **period**: how many cells you move along before the
  pattern repeats. Cells that far apart must always match.
- The period has to be the smallest one that works. A row that is all one colour has period 1, not 2.
- The cells filled in at the start are fixed.

For example, in a row of four:

| Pattern | Period |
|---|---|
| 🟦 🟦 🟦 🟦 | 1 |
| 🟨 🟦 🟨 🟦 | 2 |
| 🟨 🟦 🟦 🟨 | 3 |
| 🟨 🟨 🟨 🟦 | 4 |

New to the game? Start with the **Tutorial** in the main menu. There are 4×4, 6×6 and 8×8 grids in
three difficulties, and a daily puzzle in each size.

### About

Made by [Vinayak Niraj](https://vniraj.github.io/) with Unity. All artwork is hand-drawn with
[Aseprite](https://github.com/aseprite/aseprite), without using gen-AI. The code and the puzzle generator are on
[GitHub](https://github.com/vniraj/FourierSudokuCode).
