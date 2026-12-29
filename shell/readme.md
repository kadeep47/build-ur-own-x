# Python Shell Emulator

A minimal Python-based shell emulator that implements a basic REPL (Read–Eval–Print Loop) with support for built-in commands, external program execution, and standard Unix-like behaviors.

---

## 🧩 Inspiration & Resources

* **Build Your Own X**: [GitHub Repo](https://github.com/kadeep47/build-your-own-x?tab=readme-ov-file)
* **YouTube Demo**: [Shell Emulator Walkthrough](https://www.youtube.com/watch?v=55cohFUPZGY)

---

## 🚀 Project Overview

This application behaves like a simple Unix shell, written in Python. It supports:

1. **REPL Loop** (read → evaluate → print → loop)
2. **Built-in commands**: `exit`, `echo`, `type`
3. **External executables** via searching `$PATH` (skipping empty segments)
4. **Standard streams**:
   * **stdin**: reading user input
   * **stdout**: normal command output
   * **stderr**: error messages

---

## ⚙️ Getting Started

1. **Clone the repo**

   ```bash
   git clone https://github.com/kadeep47/build-ur-own-x.git
   cd build-ur-own-x/shell
   ```

2. **Run the shell**

   ```bash
   python3 shell_emulator.py
   ```

3. **Interact** at the `Hello $:` prompt:

   * Type commands like `echo Hello World`
   * Run system executables: `ls`, `pwd`, etc.
   * Use `exit` to quit (optionally `exit 2` for code `2`).

---

## 📐 Architecture & Key Concepts

### 1. REPL Loop

```python
while True:
    line = input("Hello $: ")  # **read**
    # parse → evaluate → print → loop
```

### 2. Parsing & Execution

* **`split()`**: splits the input into command and arguments.
* **Built-ins**: recognized before looking at `$PATH`.
* **External commands**:
  1. Search each non-empty directory in `os.getenv('PATH')`
  2. Check for an executable file matching the command name
  3. Invoke with `subprocess.run`

### 3. Standard Streams

* **stdin**: `input()` reads from terminal
* **stdout**: `print()` and `subprocess.run(capture_output=True).stdout`
* **stderr**: captured `stderr` printed via `sys.stderr`

### 4. Error Handling

* If a command is not found in `$PATH`, prints:

  ```bash
  <cmd>: command not found
  ```
* `OSError` / `subprocess.SubprocessError` exceptions during execution are caught and reported:

  ```bash
  Error running command '<cmd>': <exception message>
  ```

---

## 🔧 Implementation Notes

* **Logging**: Uses Python's `logging` module with `WARNING` level by default; routine lifecycle events are logged at `INFO`.
* **Configuration**: You can adjust logging level in `setup_logging()`.

---

## 🎯 Next Steps

* Track exit status (`$?`) and expose it in `echo $?`
* Add explicit `sys.stdout.flush()` if running with non-line-buffered stdout
* Expand `$PATH` / environment variables inside `echo`
* Add support for input/output redirection (`>`, `<`, `|`)
* Implement additional built-ins: `cd`, `export`, etc.
* Handle quoting/escaping in `split()` to support filenames with spaces.

---

*Enjoy hacking your own Python shell!*
