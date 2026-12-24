"""Give the kernel of the built site more thread workers: pool.py <site> <count>.

xeus-python starts 4 unless the page passes the module option pthreadPoolSize.
jupyterlite-xeus has no setting for it, so the default in the kernel's script
is changed.
"""

import sys
from pathlib import Path

site, count = sys.argv[1:]
for script in Path(site).glob("xeus/*/bin/xpython.js"):
    old = script.read_text()
    new = old.replace("Module.pthreadPoolSize??4", f"Module.pthreadPoolSize??{int(count)}")
    if new == old:
        sys.exit(f"{script}: default pool size not found")
    script.write_text(new)
    print(script, "starts", count, "thread workers")
