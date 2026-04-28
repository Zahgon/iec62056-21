from iec62056_21 import constants


def bcc_valid(message):
    pass


def add_bcc(message):
    """
    Returns the message with BCC added.
    Data to use starts after STX and ends with but includes ETX
    If there is a SOH in the message the calculation should be done from there.
    """
    pass


def _add_bcc(message: bytes):
    pass


def calculate_bcc(data):
    """
    Calculate BCC.
    """
    pass


def _calculate_bcc(bytes_data: bytes):
    pass


def ensure_bytes(data):
    pass
