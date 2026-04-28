import re
import typing

from iec62056_21.exceptions import Iec6205621ParseError, ValidationError
from iec62056_21 import constants, utils

ENCODING = "latin-1"


# Regex to be used for parsing data. Compiled once for reuse later.
regex_data_set = re.compile(r"^(.+)\((.*)\)")
regex_data_set_data = re.compile(r"^(.*)\*(.*)")
regex_data_just_value = re.compile(r"^\((.*)\)")


class Iec6205621Data:
    """
    Base class for IEC 62056-21 messages.
    """

    def to_representation(self):
        raise NotImplementedError("Needs to be implemented in subclass")

    def to_bytes(self):
        """
        Ensures the correct encoding to bytes.
        """
        pass

    @classmethod
    def from_representation(cls, string_data):
        raise NotImplementedError("Needs to be implemented in subclass")

    @classmethod
    def from_bytes(cls, bytes_data):
        """
        Ensures the correct decoding from  bytes.
        """
        pass


class DataSet(Iec6205621Data):

    """
    The data set is the smallest component of a response.
    It consists of an address and value with optional unit. in the format of
    {address}({value}*{unit})
    """

    EXCLUDE_CHARS = ["(", ")", "/", "!"]

    def __init__(self, value: str, address: str = None, unit: str = None):

        # TODO: in programming mode, protocol mode C the value can be up to 128 chars

        self.address = address
        self.value = value
        self.unit = unit

    def to_representation(self) -> str:
        pass

    @classmethod
    def from_representation(cls, data_set_string):
        pass

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"value={self.value!r}, "
            f"address={self.address!r}, "
            f"unit={self.unit!r}"
            f")"
        )


class DataLine(Iec6205621Data):
    """
    A data line is a list of data sets.
    """

    def __init__(self, data_sets):
        self.data_sets: typing.List[DataSet] = data_sets

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data):
        """
        Is a list of data sets  id(value*unit)id(value*unit)
        need to split after each ")"
        """
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(" f"data_sets={self.data_sets!r}" f")"


class DataBlock(Iec6205621Data):
    """
    A data block is a list of DataLines, each ended with a the line end characters
    \n\r
    """

    def __init__(self, data_lines):
        self.data_lines = data_lines

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data: str):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(data_lines={self.data_lines!r})"


class ReadoutDataMessage(Iec6205621Data):
    def __init__(self, data_block):
        self.data_block = data_block

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data: str):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(data_block={self.data_block!r})"


class CommandMessage(Iec6205621Data):
    allowed_commands = ["P", "W", "R", "E", "B"]
    allowed_command_types = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

    def __init__(
        self, command: str, command_type: str, data_set: typing.Optional[DataSet]
    ):
        self.command = command
        self.command_type = command_type
        self.data_set = data_set

        if command not in self.allowed_commands:
            raise ValueError(f"{command} is not an allowed command")
        if command_type not in self.allowed_command_types:
            raise ValueError(f"{command_type} is not an allowed command type")

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data):
        pass

    @classmethod
    def for_single_read(cls, address, additional_data=None):
        pass

    @classmethod
    def for_single_write(cls, address, value):
        pass

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"command={self.command!r}, "
            f"command_type={self.command_type!r}, "
            f"data_set={self.data_set!r}"
            f")"
        )


class AnswerDataMessage(Iec6205621Data):
    def __init__(self, data_block):
        self.data_block = data_block
        self._data = None

    @property
    def data(self):
        pass

    def _get_all_data_sets(self):
        pass

    def to_representation(self):
        # TODO: this is not valid in case reading out partial blocks.
        pass

    @classmethod
    def from_representation(cls, string_data):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(data_block={self.data_block!r})"


class RequestMessage(Iec6205621Data):
    def __init__(self, device_address=""):
        self.device_address = device_address

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}(device_address={self.device_address!r})"


class AckOptionSelectMessage(Iec6205621Data):
    """
    Only support protocol mode 0: Normal
    """

    def __init__(self, baud_char, mode_char):
        self.baud_char = baud_char
        self.mode_char = mode_char

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data):
        pass

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"baud_char={self.baud_char!r}, "
            f"mode_char={self.mode_char!r}"
            f")"
        )


class IdentificationMessage(Iec6205621Data):
    def __init__(
        self, identification: str, manufacturer: str, switchover_baudrate_char: str
    ):
        self.identification: str = identification
        self.manufacturer: str = manufacturer
        self.switchover_baudrate_char: str = switchover_baudrate_char

    def to_representation(self):
        pass

    @classmethod
    def from_representation(cls, string_data):
        pass

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"identification={self.identification!r}, "
            f"manufacturer={self.manufacturer!r}, "
            f"switchover_baudrate_char={self.switchover_baudrate_char!r}"
            f")"
        )
