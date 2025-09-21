import numpy as np
from scipy.io.wavfile import write

from tones.fsk import fsk_modulate, string_to_numpy_bits_ascii

SAMPLE_RATE = 44_100  # Hz

BAUD_RATE = 520 + 5 / 6  # bits per second
SPACE_FREQ = BAUD_RATE * 3  # Hz
MARK_FREQ = BAUD_RATE * 4  # Hz


def main() -> None:
    print("Hello from tones.same!")

    preamble = np.array((1, 0, 1, 0, 1, 0, 1, 1) * 16, np.uint8)
    same_preamble = fsk_modulate(
        preamble, SPACE_FREQ, MARK_FREQ, SAMPLE_RATE, BAUD_RATE
    )

    message = string_to_numpy_bits_ascii("ZCZC-EAS-ADR-000000+0015-0200203-MARINACA-")
    same_header = fsk_modulate(message, SPACE_FREQ, MARK_FREQ, SAMPLE_RATE, BAUD_RATE)

    one_second_pause = np.zeros(SAMPLE_RATE * 1)

    signal = np.concatenate(
        [
            one_second_pause,
            *((same_preamble, same_header, one_second_pause) * 3),
        ]
    )

    norm_signal = signal.clip(-0.5, 0.5)
    # norm_signal = signal
    # Normalize to 16-bit range
    norm_signal *= 32767 / np.max(np.abs(signal))
    norm_signal = norm_signal.astype(np.int16)

    # Save as a WAV file
    write("same.wav", SAMPLE_RATE, norm_signal)


if __name__ == "__main__":
    main()
