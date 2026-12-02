from sys import argv
from common import check_expected, get_output

received_values: dict[str, str] = get_output(argv[1], "/mnt/private_A.txt", "confidentiality")

expected_values = {
    "mode": "confidentiality",
    "open_status": "Opened",
    "identity_checked": "1",
    "identity": "same",
    "read_status": "FullRead",
    "bytes_read": "128",
    "prefix_match": "yes"
    }

check_expected(received_values, expected_values)
