"""Create an isolated development environment and register its Jupyter kernel.

Usage: python3 setup_env/create_env.py
Uses only the Python standard library; no active environment is required.
"""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import venv


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--env-dir", type=Path, default=Path(".venv"),
        help="Environment directory, relative to the repository root (default: .venv)",
    )
    parser.add_argument("--kernel-name", default="dspro", help="Jupyter kernel name")
    parser.add_argument(
        "--no-kernel", action="store_true", help="Skip Jupyter kernel registration",
    )
    args = parser.parse_args()
    if sys.version_info < (3, 11):
        parser.error("Use Python 3.11 or later to run this script.")

    env_dir = (ROOT / args.env_dir).resolve()
    python = env_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if env_dir.exists():
        if not (env_dir / "pyvenv.cfg").is_file() or not python.is_file():
            parser.error(f"Refusing to use a directory that is not a virtual environment: {env_dir}")
        # Check the environment's interpreter, which may differ from this script's.
        subprocess.run(
            [str(python), "-c", "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"],
            check=True,
        )
        print(f"Updating existing environment: {env_dir}", flush=True)
    else:
        print(f"Creating environment with Python {sys.version.split()[0]}: {env_dir}", flush=True)
        venv.EnvBuilder(with_pip=True).create(env_dir)

    subprocess.run(
        [str(python), "-m", "pip", "install", "-r", str(ROOT / "setup_env/requirements.txt")],
        cwd=ROOT, check=True,
    )
    subprocess.run([str(python), "-m", "pip", "check"], cwd=ROOT, check=True)
    # Expose this checkout's src/ to this environment, including notebook kernels.
    # A .pth file avoids per-notebook sys.path changes or packaging configuration.
    subprocess.run(
        [str(python), "-c",
         "from pathlib import Path; import sys, sysconfig; "
         "(Path(sysconfig.get_path('purelib')) / 'dspro_source.pth').write_text("
         "sys.argv[1] + '\\n', encoding='utf-8')",
         str(ROOT / "src")],
        cwd=ROOT, check=True,
    )
    if not args.no_kernel:
        subprocess.run(
            [str(python), "-m", "ipykernel", "install", "--user", "--name", args.kernel_name,
             "--display-name", f"Python ({args.kernel_name})"],
            cwd=ROOT, check=True,
        )
        print(f"Select Python ({args.kernel_name}) in your notebook editor.")
    print(f'Launch JupyterLab with: "{python}" -m jupyterlab')


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"Environment setup failed: {error}", file=sys.stderr)
        sys.exit(1)
