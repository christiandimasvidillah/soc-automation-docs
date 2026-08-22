## Curses test limitation

The curses-based TUI requires an interactive terminal. Running the TUI through a pipe, redirection, a build subprocess without a pseudo-terminal, or a background command may produce `cbreak()`/`nocbreak()` errors even when the launcher and installation are valid.

Use a validation stub or Python compilation for automated launcher tests. Use an interactive terminal for actual TUI acceptance.
