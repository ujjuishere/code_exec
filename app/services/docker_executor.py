import subprocess
import uuid
import os
import time


TEMP_DIR = "temp"


def execute_python_docker(code: str, stdin: str = ""):

    os.makedirs(TEMP_DIR, exist_ok=True)

    file_id = str(uuid.uuid4())

    file_name = f"{file_id}.py"

    file_path = os.path.join(TEMP_DIR, file_name)

    with open(file_path, "w") as file:
        file.write(code)

    start_time = time.time()

    try:

        command = [
    "docker",
    "run",

    "-i",

    "--rm",

    "--memory=128m",
    "--cpus=0.5",

    "--network=none",

    "-v",
    f"{os.path.abspath(TEMP_DIR)}:/app",

    "python:3.11",

    "python",
    f"/app/{file_name}"
]

        result = subprocess.run(
            command,
            input=stdin,
            text=True,
            capture_output=True,
            timeout=10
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