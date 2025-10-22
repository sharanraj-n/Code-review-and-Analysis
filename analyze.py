import subprocess

def run_bandit(filepath):
    try:
        result = subprocess.run(
            ['bandit', '-r', filepath, '-f', 'txt'],
            capture_output=True,
            text=True,
            timeout=30  # Prevents hangs
        )
        if result.returncode != 0:
            return f"Bandit error (code {result.returncode}):\n{result.stderr or result.stdout}"
        return result.stdout
    except Exception as e:
        return f"Bandit exception: {str(e)}"

def run_pylint(filepath):
    try:
        result = subprocess.run(
            ['pylint', filepath, '--output-format=text'],
            capture_output=True,
            text=True,
            timeout=30  # Prevents hangs
        )
        if result.returncode != 0:
            return f"Pylint error (code {result.returncode}):\n{result.stderr or result.stdout}"
        return result.stdout
    except Exception as e:
        return f"Pylint exception: {str(e)}"
