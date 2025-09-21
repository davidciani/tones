import numpy as np
import numpy.typing as npt
from bitstring import BitArray, Bits

ITA2_letters = {
    "A": Bits("0b10000"),
    "B": Bits("0b01100"),
    "C": Bits("0b00110"),
    "D": Bits("0b10100"),
    "E": Bits("0b10010"),
    "F": Bits("0b01010"),
    "G": Bits("0b01110"),
    "H": Bits("0b00101"),
    "I": Bits("0b01001"),
    "J": Bits("0b11000"),
    "K": Bits("0b11010"),
    "L": Bits("0b10110"),
    "M": Bits("0b11100"),
    "N": Bits("0b01101"),
    "O": Bits("0b11001"),
    "P": Bits("0b00111"),
    "Q": Bits("0b11110"),
    "R": Bits("0b01000"),
    "S": Bits("0b10101"),
    "T": Bits("0b00001"),
    "U": Bits("0b00011"),
    "V": Bits("0b11101"),
    "W": Bits("0b00010"),
    "X": Bits("0b10111"),
    "Y": Bits("0b10011"),
    "Z": Bits("0b01011"),
    " ": Bits("0b00100"),
}

ITA2_figures = {
    "1": Bits("0b10000"),
    "2": Bits("0b01100"),
    "3": Bits("0b00110"),
    "4": Bits("0b10100"),
    "5": Bits("0b10010"),
    "6": Bits("0b01010"),
    "7": Bits("0b01110"),
    "8": Bits("0b00101"),
    "9": Bits("0b01001"),
    "0": Bits("0b11001"),
    "-": Bits("0b11010"),
    "+": Bits("0b10110"),
    "": Bits("0b11100"),
    ",": Bits("0b01101"),
    ".": Bits("0b11110"),
    "/": Bits("0b00111"),
    "?": Bits("0b10011"),
    "(": Bits("0b11101"),
    ")": Bits("0b10111"),
    ":": Bits("0b01011"),
}

letters_shift = Bits("0b11111")
figures_shift = Bits("0b11011")


def string_to_numpy_bits_ita2(string: str) -> npt.NDArray[np.uint8]:
    encoded_chars = BitArray()
    current_mode = "letters"
    for char in string.upper():
        if char in ITA2_letters:
            if current_mode != "letters":
                encoded_chars.append(letters_shift)
                current_mode = "letters"
            encoded_chars.append(ITA2_letters[char])
        elif char in ITA2_figures:
            if current_mode != "figures":
                encoded_chars.append(figures_shift)
                current_mode = "figures"
            encoded_chars.append(ITA2_figures[char])
        else:
            raise ValueError(f"Character '{char}' not found in ITA2 character set")

    encoded_text = encoded_chars.tobytes()

    return np.unpackbits(np.frombuffer(encoded_text, np.uint8))


def string_to_numpy_bits_ascii(string: str) -> npt.NDArray[np.uint8]:
    """
    Converts a string to a numpy array of bits.

    Parameters:
    string: String to convert

    Returns:
    Numpy array of bits
    """

    return np.unpackbits(np.frombuffer(string.encode("ascii"), np.uint8))


def fsk_modulate(data, f0: int, f1: int, fs: int, baud: float):
    """
    FSK modulation of a binary data stream.

    Args:
        data: Binary data stream (array of 0s and 1s)
        f0: Frequency for '0' bit
        f1: Frequency for '1' bit
        fs: Sampling frequency
        baud: Baud rate (symbols/second)

    Returns:
        Modulated signal as a numpy array
    """

    signal = np.zeros(0)

    # samples = 1/(45.45 symbols/second) * 8000 samples/second
    for i, bit in enumerate(data):
        t = np.linspace(1, int(fs / baud), int(fs / baud), True)

        if bit == 1:
            tone = np.sin(2 * np.pi * f1 / fs * t)
        else:
            tone = np.sin(2 * np.pi * f0 / fs * t)

        signal = np.append(signal, tone)

        # for j in range(1, int(fs / baud)):
        #    if bit == 1:
        #        signal = np.append(
        #            signal,
        #            np.sin(2 * np.pi * j * (f1 / fs)),
        #        )
        #    else:
        #        signal = np.append(
        #            signal,
        #            np.sin(2 * np.pi * j * (f0 / fs)),
        #        )

    return signal
