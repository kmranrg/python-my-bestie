# Python My Bestie: code

This repository has the chapter notebooks and program files from **Python My Bestie: A
Friendly, Hands-On Guide to Python for Complete Beginners** (Second
Edition) by Kumar Anurag.

Every program is printed in full in the book. The best way to learn is
to type them in yourself. Come here when a program won't run and you
can't spot the difference, or when you want to try a project before
typing it.

## Getting the code

Click the green **Code** button above and choose **Download ZIP**,
then unzip it. Or, if you use Git:

```bash
git clone https://github.com/kmranrg/python-my-bestie.git
```

Open the `code` folder in VS Code (**File > Open Folder**). Each
chapter's files are in their own folder.

## What's inside

| Folder | Chapter | Files |
|---|---|---|
| `ch13_project_bank` | 13. Project: BankWithUs | `bank_with_us.py` |
| `ch17_modules` | 17. Modules, Packages, pip and Virtual Environments | `greetings.py` |
| `ch18_project_calculator` | 18. Project: Advanced Calculator | `calc.py`, `basic/`, `advanced/` |
| `ch20_project_employee_db` | 20. Project: Employee Database | `employee_db.py` |
| `ch21_files` | 21. Files and pathlib | `source.txt` |
| `ch23_project_fruit_store` | 23. Project: Fruit Store | `fruit_store.py` |
| `ch24_regular_expressions` | 24. Regular Expressions | sample text files |
| `ch25_project_profit_finder` | 25. Project: Supermarket Profit Finder | `profit_finder.py`, `records.txt` |
| `ch30_reading_xml` | 30. Reading XML | `cinema.xml` |
| `ch31_project_web_scraping` | 31. Project: Web Scraping | `quotes_scraper.py`, `sample_page.html` |
| `ch32_project_socket_programming` | 32. Project: Socket Programming | `server.py`, `client.py` |
| `ch33_project_email` | 33. Project: Sending Email | `send_report.py` |
| `ch34_tkinter_calculator` | 34. GUIs with tkinter: a Calculator | `calculator.py` |
| `ch35_project_guess_me` | 35. Project: Guess Me Game | `guess_me.py` |
| `ch36_project_report_mailer` | 36. Major Project: Student Report Mailer | `app.py`, `students.py`, `reports.py`, `mailer.py` |

Chapters not listed here have short examples only. Type them in from
the book, try them in the interactive shell, or open the chapter's
notebook.

## Chapter notebooks

The `notebooks` folder has a Jupyter notebook for every chapter
(`ch01_why_python.ipynb` to `ch38_where_next.ipynb`), with all of its
examples and their output. Open them in VS Code (with the Jupyter
extension), JupyterLab, or a hosted Jupyter service your school
provides. The windows in Chapters 34–36 and the sockets in Chapter 32
need Python installed on your own computer.

## Running a program

You need **Python 3.12 or later**. Open a terminal in the chapter's
folder and run the program by name, for example:

```bash
cd code/ch35_project_guess_me
python guess_me.py
```

Run each program from its own folder, because some of them read files
that sit next to them.

Only Chapter 31 needs extra libraries:

```bash
pip install requests beautifulsoup4
```

Chapter 33 and Chapter 36 send real email. They read your address and
Gmail App Password from environment variables, as Chapter 33
explains. Never type a password into a program file, and never upload
one to GitHub.

## Found a problem?

If a program doesn't work as the book says, please open an issue on
this repository. Tell me the chapter, what you ran, and the full error
message.

## Licence

The book's text, including the notebooks, is licensed under
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/):
you may share and adapt it for non-commercial purposes, with credit,
under the same licence. The program code is released under the MIT
Licence (see `code/LICENSE`), so you can use it in your own programs.
See `LICENSE` for the details and the suggested credit.
