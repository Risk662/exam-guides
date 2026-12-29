# exam-guides

אפליקציית "מדריכי מבחנים" (חדו״א 1 ולינארית), עובדת גם בלי אינטרנט: https://risk662.github.io/exam-guides/

## Updating

- `calc.json`, `linear.json`: all course content. `G` groups, `T` topics (`t` title, `l` key idea, `w` how to recognise, `k` must know, `n` watch out, `s` steps, `x` solved example, `late` maybe not taught yet), `M` glossary (`t` term, `d` explanation, `e` example). Math is KaTeX between `$`.
- `figs.js`: diagrams, and which topic or term shows each one.
- `index.html`: the app itself.
- After any change run `python3 build.py`. It refreshes the version in `sw.js`; without it, phones keep the old copy.
- A push to `main` publishes the site. Phones update on the next open with internet.
