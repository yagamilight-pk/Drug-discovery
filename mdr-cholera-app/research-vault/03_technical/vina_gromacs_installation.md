# Vina and GROMACS Installation Guide (Windows)

This guide explains how to install **AutoDock Vina** and **GROMACS** on Windows so the drug discovery pipeline can run real calculations instead of falling back to simulations.

---

## 1. Installing AutoDock Vina

AutoDock Vina is straightforward to set up on Windows as it has precompiled native binaries.

### Step-by-Step Setup:
1. Go to the [AutoDock Vina GitHub Releases](https://github.com/ccsb-scripps/AutoDock-Vina/releases).
2. Download the latest Windows release zip/executable (e.g., `vina_1.2.5_win.exe` or `vina_1.2.5_windows_x86_64.zip`).
3. Extract or place the executable in a dedicated folder (e.g., `C:\Program Files\Vina\`).
4. Rename the downloaded file to exactly `vina.exe`.
5. Add this folder to your system environment variables (`PATH`):
   - Search for **"Edit the system environment variables"** in the Windows Start Menu.
   - Click **Environment Variables...**.
   - Under **System variables**, select **Path** and click **Edit...**.
   - Click **New** and add the path to the directory (e.g., `C:\Program Files\Vina\`).
   - Click **OK** to save.
6. Verify the installation by opening a new PowerShell window and running:
   ```powershell
   vina --version
   ```

---

## 2. Installing GROMACS

GROMACS is built natively for Linux/UNIX systems. Running it on Windows is best achieved using **Windows Subsystem for Linux (WSL2)**, which offers native Linux performance.

### Option A: WSL2 Installation (Recommended)
This installs GROMACS inside a lightweight Linux container that runs alongside Windows.

1. **Install WSL2 & Ubuntu**:
   Open PowerShell as Administrator and run:
   ```powershell
   wsl --install
   ```
   Restart your computer if prompted. It will open an Ubuntu shell and ask you to create a username and password.

2. **Install GROMACS inside WSL**:
   In the Ubuntu terminal, run:
   ```bash
   sudo apt update
   sudo apt upgrade -y
   sudo apt install gromacs -y
   ```

3. **Verify GROMACS**:
   ```bash
   gmx --version
   ```

4. **Integration with Pipeline**:
   To make the Windows pipeline invoke GROMACS running inside WSL, we can use a wrapper batch script. Create a file named `gmx.bat` in a folder on your Windows `PATH` (like `C:\Program Files\GROMACS-Wrapper\`) with the following content:
   ```batch
   @echo off
   wsl gmx %*
   ```

### Option B: Native Windows Build (Advanced)
If you prefer not to use WSL2, you can build GROMACS from source or use community-contributed precompiled binaries.

1. **Pre-requisites**: Install [MSYS2](https://www.msys2.org/) or [CMake](https://cmake.org/) and a C++ compiler (like Visual Studio).
2. Follow the compiler guides on the [GROMACS Windows Compilation Page](https://manual.gromacs.org/current/install-guide/index.html).

---

## 3. Verify System Path Recognition
Once both are installed, run our environment verification script:
```powershell
python scripts/setup.py
```
You should see:
```
External tools (optional):
  AutoDock Vina: C:\...\vina.exe [OK]
  GROMACS: C:\...\gmx.bat [OK]
```
