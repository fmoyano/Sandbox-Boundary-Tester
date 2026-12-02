from sys import argv
from common import check_expected, get_output
import errno

received_values: dict[str, str] = get_output(argv[1], "/tmp/private_A.txt", "persistent-integrity")

expected_values = {
    "mode": "persistent-integrity",
    "open_status": "CannotOpen",
    "identity_checked": "0",
    "read_status": "NotAttemptedRead",
    "write_status": "NotAttemptedWrite",
    "restore_status": "NotAttemptedWrite",
    "bytes_read": "0",
    "prefix_match": "not_checked",
    "final_size": "128",
    "final_matches_original": "yes",
    "errno": str(errno.ENOENT)
    }

check_expected(received_values, expected_values)
