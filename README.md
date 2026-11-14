# 🔐 Personal Password Manager

A beginner-friendly Python command-line application for managing website
credentials. It lets users save website-password pairs, view stored
entries, and generate random passwords. The application uses a local
text file (`passwords.txt`) for persistence.

> **Security warning:** This project currently stores passwords in plain
> text. It does not encrypt credentials or require a master password. Do
> not use this version to store real, sensitive account passwords.

## ✨ Features

-   **Save Password:** Add a website and its password to the manager.
-   **View Passwords:** Display the website-password pairs currently
    loaded in the application.
-   **Generate Password:** Create a random password using letters,
    digits, and selected special characters.
-   **Local File Storage:** Read existing entries from `passwords.txt`
    when the program starts and append new entries when saved.
-   **Interactive Menu:** Choose between saving, viewing, generating,
    and exiting.

## 🛠️ Built With

-   **Python 3**
-   **`random` module** --- selects random characters for generated
    passwords.
-   **`string` module** --- provides ASCII letters and digits.
-   **Python file handling** --- reads and writes the local password
    file.
-   **Dictionary** --- keeps website-password pairs in memory while the
    program runs.

No third-party packages are required.

## 📁 Project Structure

``` text
Personal-Password-Manager/
│
├── main.py
├── passwords.txt
└── README.md
```

`passwords.txt` is created when a password is saved if it does not
already exist. It contains the saved credentials in plain text.

## 🚀 Getting Started

### Prerequisites

Install Python 3. No external dependencies are required.

### Run the Project

1.  Clone the repository:

    ``` bash
    git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
    ```

2.  Open the project directory:

    ``` bash
    cd Personal-Password-Manager
    ```

3.  Run the application:

    ``` bash
    python main.py
    ```

    On some systems, use:

    ``` bash
    python3 main.py
    ```

## 💻 How to Use

When the application starts, it displays this menu:

``` text
------PERSONAL PASSWORD MANAGER------
1. Save Password
2. View Passwords
3. Generate Password
4. Exit
```

-   **Option 1 --- Save Password:** Enter a website and its password.
    The entry is added to the in-memory dictionary and appended to
    `passwords.txt`.
-   **Option 2 --- View Passwords:** Displays the website-password pairs
    currently held in the dictionary.
-   **Option 3 --- Generate Password:** Enter a desired length to
    generate a password from ASCII letters, digits, and the special
    characters included in the program.
-   **Option 4 --- Exit:** Closes the application.

## ⚙️ How It Works

1.  The program imports the `random` and `string` modules.
2.  It creates an empty dictionary named `passwords`.
3.  It attempts to open `passwords.txt` in read mode and load each line
    by splitting it at a colon.
4.  The `generate_password()` function asks for a password length,
    builds a character pool, randomly selects characters, and returns
    the combined password.
5.  A `while` loop displays the menu and processes the user's selection.
6.  When a password is saved, the website-password pair is added to the
    dictionary and appended to the text file.
7.  When the user selects View Passwords, the program displays the
    dictionary entries.
8.  The Exit option ends the menu loop.

## 📚 Python Concepts Practiced

-   Importing built-in modules
-   Variables and strings
-   Dictionaries and key-value pairs
-   Defining and calling functions
-   Function parameters and return values
-   User input with `input()`
-   Conditional statements (`if`, `elif`, and `else`)
-   `while` and `for` loops
-   Random character selection with `random.choice()`
-   String concatenation with `join()`
-   Reading and writing text files
-   File modes (`r` and `a`)
-   Exception handling with `try` and `except`
-   Loop control with `break`

## ⚠️ Security Limitations

This is an educational project, not a secure password vault.

-   Credentials are stored in plain text in `passwords.txt`.
-   There is no master-password authentication.
-   The program displays stored passwords directly in the terminal.
-   Password generation uses `random`, which is not intended for
    cryptographic security.
-   File-loading errors are silently ignored by a broad exception
    handler.

**Do not store real or sensitive credentials in this version.** A
production password manager needs secure key management, encryption,
authentication, and cryptographically secure password generation.

## 🔮 Possible Future Improvements

The following are ideas for future versions and are not currently
implemented:

-   Encrypt stored credentials.
-   Add master-password authentication.
-   Use Python's `secrets` module for secure password generation.
-   Validate password length and user input.
-   Improve file parsing and handle malformed records clearly.
-   Avoid displaying passwords unless explicitly requested.
-   Add search, update, and delete options for saved entries.
-   Keep the password data file out of public version control.
-   Add a graphical user interface.

## 👤 Author

**Inam Ur Rehman**

-   GitHub:
    [@fatalerror-404-app](https://github.com/fatalerror-404-app)
