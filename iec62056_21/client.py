import time
import logging

from iec62056_21 import messages, constants, transports, exceptions

logger = logging.getLogger(__name__)


class Iec6205621Client:
    """
    A client class for IEC 62056-21. Only validated with meters using mode C.
    """

    BAUDRATES_MODE_C = {
        "0": 300,
        "1": 600,
        "2": 1200,
        "3": 2400,
        "4": 4800,
        "5": 9600,
        "6": 19200,
    }
    ALLOWED_MODES = [
        "readout",
        "programming",
        "binary",
        "manufacturer6",
        "manufacturer7",
        "manufacturer8",
        "manufacturer9",
    ]
    MODE_CONTROL_CHARACTER = {
        "readout": "0",
        "programming": "1",
        "binary": "2",
        "manufacturer6": "6",
        "manufacturer7": "7",
        "manufacturer8": "8",
        "manufacturer9": "9",
    }
    SHORT_REACTION_TIME = 0.02
    REACTION_TIME = 0.2

    def __init__(
        self,
        transport,
        device_address="",
        password="00000000",
        battery_powered=False,
        error_parser_class=exceptions.DummyErrorParser,
    ):

        self.transport = transport
        self.device_address = device_address
        self.password = password
        self.battery_powered = battery_powered
        self.identification = None
        self._switchover_baudrate_char = None
        self.manufacturer_id = None
        self.use_short_reaction_time = False
        self.error_parser = error_parser_class()
        self._current_baudrate: int = 300

        if self.transport.TRANSPORT_REQUIRES_ADDRESS and not self.device_address:
            raise exceptions.Iec6205621ClientError(
                f"The transported used ({self.transport}) requires a device address "
                f"and none was supplied."
            )

    @property
    def switchover_baudrate(self):
        """
        Shortcut to get the baud rate for the switchover.
        """
        pass

    def read_single_value(self, address, additional_data="1"):
        """
        Reads a value from an address in the device.

        :param address:
        :param additional_data:
        :return:
        """
        pass

    def write_single_value(self, address, data):
        """
        Writes a value to an address in the device.

        :param address:
        :param data:
        :return:
        """
        pass

    def connect(self):
        """
        Connect to the device
        """
        pass

    def disconnect(self):
        """
        Close connection to device
        """
        pass

    def startup(self):
        """
        Initial communication to start the session with the device. Sends a
        RequestMessage and receives identification message.
        """
        pass

    def access_programming_mode(self):
        """
        Goes through the steps to set the meter in programming mode.
        Returns the password challenge request to be acted on.
        """
        pass

    def standard_readout(self):
        """
        Goes through the steps to read the standard readout response from the device.
        """
        pass

    def send_password(self, password=None):
        """
        On receiving the password challenge request one must handle the password
        challenge according to device specification and then send the password.
        :param password:
        """
        pass

    def send_break(self):
        """
        Sending the break message to indicate that one wants to stop the
        communication.
        """
        pass

    def ack_with_option_select(self, mode):
        """
        After receiving the identification one needs to respond with an ACK including
        the different options for the session. The main usage is to control the
        mode. readout, programming, or manufacturer specific. The baudrate change used
        will be the one proposed by the device in the identification message.

        :param mode:
        """
        pass

    def send_init_request(self):
        """
        The init request tells the device they you want to start a session with it.
        When using the optical interface on the device there is no need to send the
        device address in the init request since there can be only one meter.
        Over TCP or bus-like transports like RS-485 you will need to specify the meter
         you want to talk to by adding the address in the request.

        """
        pass

    def read_identification(self):
        """
        Properly receive the identification message and parse it.
        """
        pass

    def send_battery_power_startup_sequence(self, fast=False):
        """
        Battery powered devices require a startup sequence of null bytes to
        activate
        There is a normal and a fast start up sequence defined in the protocol.

        Normal:
            Null chars should be sent to the device for 2.1-2.3 seconds with a maximum
            of 0,5 seconds between them.
            After the last charachter the client shall wait 1.5-1,7 seconds until it
            sends the request message

        :param fast:
        """
        pass

    def _recv_ack(self):
        """
        Simple way of receiving an ack or nack.
        """
        pass

    def read_response(self, timeout=None):
        """
        Reads the response from a device and parses it to the correct message type.

        :param timeout:
        """
        pass

    @property
    def reaction_time(self):
        """
        The device can define two different reaction times. Depending if the third
        letter in the manufacturer ID in the identification request is in lower case the
        shorter reaction time is used.
        """
        pass

    def rest(self, duration=None):
        """
        The protocol needs some timeouts between reads and writes to enable the device
        to properly parse a message and return the result.
        """
        pass

    @classmethod
    def with_serial_transport(
        cls,
        port,
        device_address="",
        password="00000000",
        battery_powered=False,
        error_parser_class=exceptions.DummyErrorParser,
    ):
        """
        Initiates the client with a serial transport.

        :param port:
        :param device_address:
        :param password:
        :param battery_powered:
        :return:
        """
        pass

    @classmethod
    def with_tcp_transport(
        cls,
        address,
        device_address="",
        password="00000000",
        battery_powered=False,
        error_parser_class=exceptions.DummyErrorParser,
    ):
        """
        Initiates the client with a TCP Transport.

        :param address:
        :param device_address:
        :param password:
        :param battery_powered:
        :return:
        """
        pass
