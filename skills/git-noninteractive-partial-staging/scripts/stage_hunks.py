import re, subprocess, sys
# usage: stage_hunks.py <path> <regex>  — stage only the -U0 hunks of <path> whose text matches <regex>
path, pattern = sys.argv[1], sys.argv[2]
diff = subprocess.run(["git", "diff", "-U0", "--", path], capture_output=True, text=True, check=True).stdout
header, *hunks = re.split(r"(?m)^(?=@@ )", diff)
selected = [h for h in hunks if re.search(pattern, h)]
if not selected:
    sys.exit(f"no hunks of {path} match {pattern!r}")
subprocess.run(["git", "apply", "--cached", "--unidiff-zero", "-"], input=header + "".join(selected), text=True, check=True)
print(f"staged {len(selected)} of {len(hunks)} hunks from {path}")
