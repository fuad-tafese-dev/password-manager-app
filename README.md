# Password Manager App

This is a password manager I built with Python and Tkinter while learning about JSON files and error handling. I can save a website, email, and password, generate a strong random password, and search for a saved login by website name.

Generated passwords are copied to my clipboard automatically with `pyperclip`, which I found very convenient. Saved entries go into a local `data.json` file.

Honest warning: this is a learning project. Passwords are stored as plain text in `data.json`, so please do not use it for real accounts, and never commit a real `data.json` to GitHub.

## How to run it

You need Python:

```
pip install pyperclip
python main.py
```

The code loads the logo from a `../day_29/logo.png` path, so you may need to adjust that to point at the `logo.png` in this repo.

Fuad Tafese — github.com/fuad-tafese-dev
