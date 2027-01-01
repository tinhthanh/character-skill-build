"""The review page tools/actions.html finds an action by its Vietnamese script words: tools/action-words.json must match the
tables of tools/script.py (regenerate with `python3 tools/action_words.py`)."""
from .common import *


@case('actionwords', uses=('script',))
def actionwords(work, problems):
    done = subprocess.run([sys.executable, os.path.join(HERE, 'action_words.py'), '--check'], capture_output=True, text=True)
    if done.returncode != 0: problems.append((done.stderr or done.stdout).strip()[-400:])
