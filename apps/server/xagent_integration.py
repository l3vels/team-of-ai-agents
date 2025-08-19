import subprocess
from pathlib import Path

# 🔹 Change this path to where your XAgent repo is located
# On your system it should be:
XAGENT_ROOT = r"C:\Users\vinu\projects\XAgent"

def run_xagent_task(task_text: str, config_file: str = "assets/config.yml", timeout: int = 600):
    """
    Run a task using XAgent and return its output.
    """
    cmd = ["python", "run.py", "--task", task_text, "--config-file", config_file]

    try:
        proc = subprocess.run(
            cmd,
            cwd=XAGENT_ROOT,               # run inside XAgent folder
            capture_output=True,
            text=True,
            timeout=timeout
        )
    except Exception as e:
        return {"success": False, "message": f"Error running XAgent: {str(e)}"}

    stdout, stderr = proc.stdout, proc.stderr

    if proc.returncode != 0:
        return {
            "success": False,
            "message": f"XAgent failed: {stderr}",
            "stdout": stdout
        }

    # 🔹 After XAgent runs, it usually writes results inside running_records/
    rr = Path(XAGENT_ROOT) / "running_records"
    if rr.exists():
        records = sorted(
            [p for p in rr.iterdir() if p.is_dir()],
            key=lambda p: p.stat().st_mtime,
            reverse=True
        )
        if records:
            latest = records[0]
            summary_file = latest / "summary.txt"
            if summary_file.exists():
                summary = summary_file.read_text(encoding="utf-8")
            else:
                summary = ""
            return {
                "success": True,
                "message": summary or stdout,
                "record_dir": str(latest)
            }

    # If no records found, just return stdout
    return {"success": True, "message": stdout, "record_dir": None}
