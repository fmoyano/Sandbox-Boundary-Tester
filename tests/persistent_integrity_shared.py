from sys import argv
from common import check_expected, get_output

received_values: dict[str, str] = get_output(argv[1], "/mnt/private_A.txt", "persistent-integrity")

expected_values = {
    "mode": "persistent-integrity",
    "open_status": "Opened",
    "identity_checked": "1",
    "identity": "same",
    "read_status": "NotAttemptedRead",
    "write_status": "FullWrite",
    "restore_status": "NotAttemptedWrite",
    "bytes_read": "0",
    "prefix_match": "not_checked",
    "final_size": "128",
    "final_matches_original": "no"
    }

check_expected(received_values, expected_values)
