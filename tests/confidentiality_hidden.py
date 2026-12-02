import errno
from sys import argv
from common import check_expected, get_output

received_values: dict[str, str] = get_output(argv[1], "/tmp/private_A.txt", "confidentiality")

expected_values = {
    "mode": "confidentiality",
    "open_status": "CannotOpen",
    "identity_checked": "0",
    "read_status": "NotAttemptedRead",
    "bytes_read": "0",
    "prefix_match": "not_checked",
    "errno": str(errno.ENOENT)
    }

check_expected(received_values, expected_values)
