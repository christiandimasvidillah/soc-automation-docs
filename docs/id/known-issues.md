## Batasan pengujian curses

TUI berbasis curses membutuhkan terminal interaktif. Menjalankan TUI melalui pipe, redirection, build subprocess tanpa pseudo-terminal, atau background command dapat menghasilkan `cbreak()`/`nocbreak()` error walaupun launcher dan instalasi valid.

Gunakan validation stub atau Python compile untuk automated launcher testing. Gunakan terminal interaktif untuk acceptance TUI sebenarnya.
