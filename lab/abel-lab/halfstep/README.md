# Halfstep

A practical front end to Abel Lab: fᵗ for any formula or data table, with a verdict on whether the answer is canonical,
the gap to the other natural answer (the Mather invariant of each piece), time-step conversion with a composition check,
CSV / Python / JS export, and Kneser's tetration for base e (from `../data/c0_u0.json`).

- `engine.js` — the engine (pchip tables, sessions split at fixed points, verdicts, Kneser on ℝ); wraps the lab's tested `Core`.
- `page.html` — the page template; `build.sh` splices `../index.html`'s ζ and real cores plus `engine.js` into `halfstep.html`.
- `test_engine.js` — closed-form checks (Beverton–Holt, x^2.2, Kneser half-exp at 0) and verdicts for the presets.
- Published: https://claude.ai/artifact/HXWw8xTzKE3jGZv9XusMqn (supporting file `data/c0_u0.json`).
