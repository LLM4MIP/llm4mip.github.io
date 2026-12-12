"""Execute an unchanged frozen Python checker on the current CPU allocation."""
import argparse, os, runpy, sys
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--root',required=True);a.add_argument('script');a.add_argument('args',nargs=argparse.REMAINDER);v=a.parse_args()
root=Path(v.root).resolve();script=(root/v.script).resolve()
if not script.is_relative_to(root):a.error('script must be inside replay root')
if hasattr(os,'sched_getaffinity'):
    allowed=sorted(os.sched_getaffinity(0))[:8];original=os.sched_setaffinity
    def affinity(pid,requested):original(pid,set(allowed[:max(1,min(len(requested),len(allowed)))]))
    os.sched_setaffinity=affinity
os.chdir(root);sys.path.insert(0,str(root));sys.path.insert(0,str(script.parent));sys.argv=[str(script)]+v.args
runpy.run_path(str(script),run_name='__main__')
