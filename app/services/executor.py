import subprocess
import uuid
import os
import time


TEMP_DIR = "temp"


def execute_python(code: str, stdin: str = ""):

    os.makedirs(TEMP_DIR, exist_ok=True)

    file_id = str(uuid.uuid4())

    file_path = os.path.join(TEMP_DIR, f"{file_id}.py")

    with open(file_path, "w") as file:
        file.write(code)

    start_time = time.time()

    try:

        result = subprocess.run(
            ["python", file_path],
            input=stdin,
            text=True,
            capture_output=True,
            timeout=5
        )

        execution_time = round(time.time() - start_time, 3)

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode,
            "execution_time": execution_time,
            "status": "success"
            if result.returncode == 0
            else "error"
        }

    except subprocess.TimeoutExpired:

        execution_time = round(time.time() - start_time, 3)

        return {
            "stdout": "",
            "stderr": "Execution timed out",
            "exit_code": -1,
            "execution_time": execution_time,
            "status": "timeout"
        }

    finally:

        if os.path.exists(file_path):
            os.remove(file_path)