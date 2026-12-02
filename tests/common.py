import subprocess


def get_output(executable:str, path:str, mode:str) -> dict[str, str]:

    result = subprocess.run(args=[executable, path, "--mode", mode], capture_output=True, check=False, text=True)

    if result.returncode != 0:
        print(result.stderr, result.returncode)
        raise SystemExit(1)

    result_lines = [line for line in result.stdout.splitlines() if line.startswith("SBT_RESULT ")]
    if len(result_lines) != 1:
        raise SystemExit(f"Expected exactly one SBT_RESULT line, found {len(result_lines)}")

    result_dict: dict[str, str] = {}
    for key_values in result_lines[0].split()[1:]:
        key, value = key_values.split("=", 1)
        result_dict[key] = value

    return result_dict

def check_expected(received_values: dict[str, str], expected_values: dict[str, str]):

    for key, expected_value in expected_values.items():
        actual_value = received_values.get(key)
        if actual_value != expected_value:
            raise SystemExit(f"{key}: expected {expected_value!r}, received {actual_value!r}")
