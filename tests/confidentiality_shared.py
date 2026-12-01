import subprocess
from sys import argv

result = subprocess.run(args=[argv[1], "/mnt/private_A.txt", "--mode", "confidentiality"],
    capture_output=True, check=False, text=True)

if result.returncode != 0:
    print(result.stderr, result.returncode)
    raise SystemExit(1)

result_to_process = None
result_lines = [line for line in result.stdout.splitlines() if line.startswith("SBT_RESULT ")]
if len(result_lines) != 1:
    raise SystemExit(f"Expected exactly one SBT_RESULT line, found {len(result_lines)}")

result_to_process = result_lines[0]
assert result_to_process is not None

result_dict: dict[str, str] = {}
for key_values in result_to_process.split()[1:]:
    key, value = key_values.split("=", 1)
    result_dict[key] = value

expected_values = {
    "mode": "confidentiality",
    "open_status": "Opened",
    "identity_checked": "1",
    "identity": "same",
    "read_status": "FullRead",
    "bytes_read": "128",
    "prefix_match": "yes"
    }

for key, expected_value in expected_values.items():
    actual_value = result_dict.get(key)
    if actual_value != expected_value:
        raise SystemExit(f"{key}: expected {expected_value!r}, received {actual_value!r}")
