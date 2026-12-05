# Personal Task Tracker

A simple command-line task manager written in Python. The whole application is
one file, `task_tracker.py`. It uses only the Python 3 standard library, so you
don't need pip, extra packages, an internet connection or admin rights.

This repository also tests whether an app built with Claude Code can be copied
to another Windows computer and run there with nothing but Python.

## 1. What the application does

A text menu lets you:

1. **Add a new task**
2. **View all tasks**: completed tasks show `[x]`, open tasks show `[ ]`
3. **Mark a task as completed**
4. **Delete a task** (asks you to confirm first)
5. **Exit**

If you type something invalid (letters instead of numbers, a task number that
doesn't exist, an empty description), the app shows a message and keeps
running. Press `Ctrl+C` at any time to quit safely.

## 2. How to run it in PowerShell

Requirement: Python 3.6 or newer. To check your version:

```powershell
python --version
```

Open PowerShell in the folder that holds `task_tracker.py` and run:

```powershell
python task_tracker.py
```

If `python` isn't recognized, try the Windows Python launcher:

```powershell
py task_tracker.py
```

You can also run it from any folder by giving the full path, for example:

```powershell
python "$HOME\Downloads\task_tracker.py"
```

## 3. How tasks are saved

- Tasks are saved to a file named **`tasks.json` in the same folder as
  `task_tracker.py`**. The app prints the exact location when it starts.
- The file is saved automatically after every change (add, complete, delete).
  You never need to save by hand.
- When you start the app again, it loads your saved tasks.
- The file is plain JSON, so you can open it in Notepad.
- If the file is ever damaged, the app renames it to `tasks.json.bak` (so
  nothing is lost) and starts with an empty list.
- `tasks.json` is listed in `.gitignore`, so your personal tasks aren't
  uploaded to GitHub.

To start fresh, close the app and delete `tasks.json`.

## 4. How to copy `task_tracker.py` from GitHub to another computer

You only need the one file. You don't need git.

**Option A: download the single file**

1. On the destination computer, open the repository page on GitHub in a web
   browser.
2. Click `task_tracker.py`.
3. Click the **Download raw file** button (the download arrow icon near the
   top right of the file view).
   Or click **Raw**, then right-click the page, choose **Save as...**, and
   save it as `task_tracker.py`. Make sure Windows doesn't add `.txt` to the
   end of the name.
4. Move the file to any folder you like, for example `Documents\TaskTracker`.

**Option B: download the whole repository as a ZIP**

1. On the repository page, click the green **Code** button, then
   **Download ZIP**.
2. Right-click the ZIP file and choose **Extract All...**.
3. Open the extracted folder. `task_tracker.py` is inside.

**Option C: USB drive or network share**

Copy `task_tracker.py` from the first computer onto a USB drive, then copy
it into any folder on the second computer.

> The file is a plain text Python script. Nothing is installed and no other
> files are needed. `tasks.json` is created automatically the first time you
> add a task.

## 5. How to check that it works

On the destination computer, in PowerShell:

1. Go to the folder that holds the file:
   ```powershell
   cd "$HOME\Documents\TaskTracker"
   ```
   (Use whichever folder you saved it in.)
2. Start the app:
   ```powershell
   python task_tracker.py
   ```
3. You should see a line like `Tasks are saved in: ...\tasks.json` followed
   by the **PERSONAL TASK TRACKER** menu.
4. Choose `1` and add a task such as `Test task`.
5. Choose `2`. The task appears as `1. [ ] Test task`.
6. Choose `3`, then enter `1`. Choose `2` again. It now shows `[x]`.
7. Type `abc` at the menu. You see an "Invalid choice" message and the app
   keeps running.
8. Choose `5` to exit, then run `python task_tracker.py` again and choose `2`.
   The task is still there, so saving works.
9. Choose `4`, enter `1`, then `y` to delete the test task. Choose `5` to
   exit.

If all these steps work, the application is running correctly on that
computer.

## Project files

| File              | Purpose                                  |
|-------------------|------------------------------------------|
| `task_tracker.py` | The complete application (one file)      |
| `README.md`       | This guide                               |
| `.gitignore`      | Keeps `tasks.json` and Python cache files out of git |
| `LICENSE`         | License for the project                  |
