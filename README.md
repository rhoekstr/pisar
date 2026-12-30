# Pisar

Pisar is an original typeface for interfaces, with a Franklin Gothic build, plain capitals and flat feet on a few letters that are easy to confuse. The name is a Slavic word for "scribe" and is pronounced PEE-sar. Every character is a whole number of grid units wide, and bold and italic take the same space as regular.

**Pisar Fixed** is a companion family where every character is the same width, for code, tables and anything else that has to line up.

**Status:** draft 0.2. Both families have Western and Central European letters and common symbols. Letter shapes will still change.

![Pisar in a sample settings screen, one phrase in regular, bold, italic and bold italic, and lookalikes such as I l 1 and O 0](docs/images/interface-sample.png)

![Pisar Fixed in a small price table with aligned columns, a line of lookalikes in italic, and a line of code](docs/images/fixed-sample.png)

- **Try it:** open `tester/index.html` in a browser.
- **Compare it:** the [font playground](https://pisar.awrylabs.com/) puts Pisar beside other fonts, blurs them, shows what a computer reads, and has a letter game and a short illustrated history of type. To run your own copy, open `playground/index.html`. Its reading test needs a web server: run `python3 -m http.server` in this folder (`python` on Windows), then open `http://localhost:8000/playground/`.
- **Check it on your device:** the [device check page](https://pisar.awrylabs.com/check/) takes about five minutes, and [Platform checks](docs/platform-checks.md) explains what helps most.
- **Install it:** the files are in `fonts/ttf`, four for each family. Web versions are in `fonts/webfonts`.
- **Change it:** [CONTRIBUTING.md](CONTRIBUTING.md) has the commands and rules, and the [design document](docs/PRD.md) has the reasons.

`reference/` holds Libre Franklin and Atkinson Hyperlegible Next, used only for comparison. Both are under the SIL Open Font License, included beside each file.

## License

Both families are licensed under the [SIL Open Font License 1.1](OFL.txt). You can use, embed, modify and share them, but not sell them on their own. The old pages in `playground/booklet/` aren't covered by that license. [Their sources](playground/booklet/README.md) are listed there.
