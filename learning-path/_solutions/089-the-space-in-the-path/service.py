"""
service.py: write the systemd unit file that runs mini-Kiro in the background.

    python3 service.py FOLDER [PORT]     prints the unit for mini-Kiro in FOLDER
"""

import sys
from pathlib import PurePosixPath

PYTHON = "/usr/bin/python3"


def unit_escape(text):
    """Safe inside a unit file, where "%" starts a specifier: "%" -> "%%"."""
    return str(text).replace("%", "%%")


def unit_quote(text):
    """
    One word for ExecStart=: in double quotes, with every \\ written \\\\
    and every " written \\", "$" doubled (it starts a variable) and "%"
    doubled (it starts a specifier).
    """
    text = unit_escape(text).replace("\\", "\\\\").replace('"', '\\"').replace("$", "$$")
    return f'"{text}"'


def unit_text(folder, port=8089, python=PYTHON):
    """The minikiro.service unit for a mini-Kiro in `folder`."""
    script = PurePosixPath(folder) / "server.py"
    return f"""[Unit]
Description=mini-Kiro (http://localhost:{port})
After=network.target

[Service]
Type=simple
WorkingDirectory={unit_escape(folder)}
ExecStart={unit_quote(python)} {unit_quote(script)} --port {port}
Environment=PYTHONUNBUFFERED=1
Restart=on-failure
RestartSec=3

[Install]
WantedBy=default.target
"""


# ---- what systemd would do with it (for the checks; don't change) ----------

def split_exec(value):
    """
    Split an ExecStart= value into words the way systemd does (simplified):
    spaces separate words, "double quotes" keep spaces inside a word, and
    inside quotes \\" is " and \\\\ is \\. Everywhere, %% is % and $$ is $.
    A lone % or $ raises ValueError: systemd would replace it.
    """
    words, word, quoted, started = [], [], False, False
    i = 0
    while i < len(value):
        char = value[i]
        following = value[i + 1] if i + 1 < len(value) else ""
        if char in "%$":
            if following != char:
                kind = "specifier" if char == "%" else "variable"
                raise ValueError(f"systemd would read {char}{following} as a {kind}")
            word.append(char)
            started = True
            i += 2
            continue
        if quoted:
            if char == "\\" and following in ('"', "\\"):
                word.append(following)
                i += 2
                continue
            if char == '"':
                quoted = False
            else:
                word.append(char)
        elif char == '"':
            quoted = started = True
        elif char == " ":
            if started:
                words.append("".join(word))
                word, started = [], False
        else:
            word.append(char)
            started = True
        i += 1
    if quoted:
        raise ValueError("a quote is never closed")
    if started:
        words.append("".join(word))
    return words


def exec_words(folder, port=8089, python=PYTHON):
    """The words systemd would run for the unit_text() of `folder`."""
    for line in unit_text(folder, port, python).splitlines():
        if line.startswith("ExecStart="):
            return split_exec(line[len("ExecStart="):])
    raise ValueError("no ExecStart= line")


def working_directory(folder):
    """What systemd would use as the working directory (%% read as %)."""
    for line in unit_text(folder).splitlines():
        if line.startswith("WorkingDirectory="):
            value = line[len("WorkingDirectory="):]
            if "%" in value.replace("%%", ""):
                raise ValueError("a lone % would be read as a specifier")
            return value.replace("%%", "%")
    raise ValueError("no WorkingDirectory= line")


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python3 service.py FOLDER [PORT]")
    print(unit_text(sys.argv[1], int(sys.argv[2]) if len(sys.argv) == 3 else 8089), end="")


if __name__ == "__main__":
    main()
