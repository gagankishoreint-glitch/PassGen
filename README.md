# PassGen

A lightweight, local password generation application built with Python and Tkinter. It offers three distinct generation strategies ranging from memorable passphrases to cryptographically secure random character strings, operating entirely offline without AI or external web APIs.

| Diceware Passphrases | GAGU Algorithm | Secure Random |
| :---: | :---: | :---: |
| ![Diceware Interface](screenshots/diceware.png) | ![GAGU Interface](screenshots/gagu.png) | ![Random Interface](screenshots/random.png) |

---

## Key Features

- **Diceware Generation**: Produces memorable, multi-word passphrases by mapping cryptographically generated 5-digit rolls against a local dictionary (`dice.txt`).
- **GAGU Algorithm**: A custom string-manipulation pipeline that obfuscates user-provided keywords through reversal, token skipping, and special-character substitution.
- **Cryptographic Random Generator**: Uses Python's native `secrets` module to generate high-entropy character strings with configurable lengths and customizable special-character sets.
- **Clipboard Integration**: One-click copying to transfer generated credentials directly to your clipboard.

---

## Generation Methods

### 1. Diceware Strategy (recommended for memorable passphrases)

Generates passphrases designed for human memorability without sacrificing security. The algorithm selects words from `dice.txt` using entropy derived from the standard 5-dice roll lookup method.

> **Tip:** For strong protection, use at least **6 words**. Short passphrases (2–4 words) are memorable but easier to crack.

### 2. GAGU Algorithm (obfuscation, not cryptographic strength)

Designed to convert non-sensitive user keywords into unpredictable strings. The processing loop evaluates each token and randomly applies one of three operations:

- **Reverse**: Inverts the character sequence of the keyword.
- **Skip**: Omits the keyword token completely.
- **Substitute**: Replaces the word with a randomly chosen special character.

> **Caution:** GAGU is an obfuscation technique, not a cryptographically secure generator. Do not use it for high-value credentials. Use the **Random** generator instead when strength matters.

### 3. Random Character Generator

Generates pure random passwords suitable for strict password requirements. Users can set custom lengths (up to 64 characters) and specify custom sets of symbols. All output is drawn from Python's `secrets` module (a CSPRNG).

---

## Installation & Running

### Requirements

- Python 3.10 or higher
- Tkinter library support (`python-tk`)

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/gagankishoreint-glitch/PassGen.git
   cd PassGen
   ```

2. **Install Tkinter (if missing):**
   - Debian/Ubuntu: `sudo apt-get install python3-tk`
   - macOS: Tkinter is usually included with the python.org installer.
   - Windows: Tkinter is included with the official Python installer.

3. **Run the GUI:**
   ```bash
   python3 app.py
   ```

4. **Or run the command-line version:**
   ```bash
   python3 main.py
   ```

---

## Security notes

- The **Random** generator and **Diceware** selection use `secrets`, Python's cryptographically secure RNG.
- The **GAGU** algorithm uses `secrets` internally, but its output is keyword-derived obfuscation and should not be treated as a high-entropy credential.
- Generated passwords are never sent over the network; everything runs locally.

---

## Project structure

| File | Purpose |
| :--- | :--- |
| `generators.py` | Pure generation logic (Diceware, GAGU, Random) — no GUI dependency |
| `app.py` | Tkinter desktop GUI |
| `main.py` | Command-line interface |
| `dice.txt` | Diceware word list |
| `tests/test_generators.py` | Test suite |
| `pyproject.toml` | Ruff lint configuration |
| `.github/workflows/ci.yml` | GitHub Actions: tests + lint on push/PR |
| `LICENSE` | MIT License |

---

## Contributing

Pull requests are welcome. Please run the test suite and linter before submitting:

```bash
python -m pip install pytest ruff
python -m pytest
ruff check .
```

---

## License

This project is licensed under the [MIT License](LICENSE).
