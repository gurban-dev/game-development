# Python Environment Setup

## 1. Create a Virtual Environment

The purpose of a virtual environment is to isolate the external Python packages that a project depends on.

Make sure you are in your project's directory in the command line.

Create a virtual environment folder named `.echoes_venv`:

```powershell
python -m venv .echoes_venv
```

## 2. Activate the Virtual Environment

If you are using Windows PowerShell, activate the virtual environment:

```powershell
.echoes_venv\Scripts\Activate.ps1
```

If Windows is blocking PowerShell scripts, change your execution policy:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Once the virtual environment has been activated, you can begin installing dependencies.

## 3. Create requirements.in

The `requirements.in` file records the dependencies that are explicitly included in the project.

For example:

```text
pygame
```

As your project grows, you can add additional external Python packages to this file.

## 4. Install pip-tools

With the virtual environment activated, install `pip-tools`:

```powershell
python -m pip install pip-tools
```

`pip-tools` provides two useful commands:

- **pip-compile:** Reads the packages listed in `requirements.in` and generates a `requirements.txt` file containing the resolved dependencies and their pinned version numbers.
- **pip-sync:** Synchronizes your virtual environment with the packages listed in `requirements.txt`. It installs missing packages and uninstalls packages that are not listed.

## 5. Generate requirements.txt

Compile the `requirements.in` file to generate `requirements.txt`:

```powershell
pip-compile requirements.in
```

The generated `requirements.txt` file records the external Python packages that the project depends on, including their specific version numbers.

Whenever you add or remove dependencies in `requirements.in`, run `pip-compile` again to update `requirements.txt`.

To synchronize your virtual environment with the updated requirements, run:

```powershell
pip-sync requirements.txt
```

**Note:** `pip-sync` removes packages that are not listed in `requirements.txt`. Make sure that the file includes all the packages you need before running this command.

## 6. Configure .gitignore

The `.gitignore` file tells Git which files and directories it should ignore when tracking the project.

For example, you generally want to exclude your virtual environment folder because it contains locally installed packages that should not be committed to version control.

Add the following entries to your `.gitignore` file:

```gitignore
.echoes_venv/
__pycache__/
*.py[cod]
```

You should commit both `requirements.in` and `requirements.txt` to Git so that other developers can reproduce your project's dependency setup.