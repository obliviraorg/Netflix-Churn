"""Optional helper: makes the gallery images use absolute GitHub URLs so they also show in the editor preview and on mobile.
Usage (inside the repo folder):  python set_github_username.py YOUR-GITHUB-USERNAME
The repository name defaults to this folder's name; the branch is assumed to be 'main'."""
import re, sys, pathlib
if len(sys.argv) < 2: sys.exit("Usage: python set_github_username.py YOUR-GITHUB-USERNAME [repo-name] [branch]")
user = sys.argv[1]; here = pathlib.Path(__file__).resolve().parent
repo = sys.argv[2] if len(sys.argv) > 2 else here.name; branch = sys.argv[3] if len(sys.argv) > 3 else "main"
p = here / "README.md"; t = p.read_text(encoding="utf-8")
base = f"https://raw.githubusercontent.com/{user}/{repo}/{branch}/"
t = re.sub(r'src="figures/', f'src="{base}figures/', t); p.write_text(t, encoding="utf-8"); print("Updated README.md ->", base + "figures/...")
