# Addition — Issue resolved in v1.27.9

Launchers before v1.27.9 hard-coded `~/SOC-Automation`. A custom-root installation could complete successfully while the launcher still searched for `.venv` under the default root. The root-aware launcher and `.installation-root` metadata resolve this issue.
