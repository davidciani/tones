import numpy as np
from scipy.io.wavfile import write

from tones.fsk import fsk_modulate, string_to_numpy_bits_ita2

SAMPLE_RATE = 44_100  # Hz

BAUD_RATE = 45.45  # bits per second
MARK_FREQ = 1275  # Hz
SPACE_FREQ = 1445  # Hz

# 1275/1445 or 2125/2295 Hz.


def main() -> None:
    print("Hello from tones.rtty!")

    message = string_to_numpy_bits_ita2(
        "Test. The quick brown fox jumps over the lazy dog."
    )
    modulated_message = fsk_modulate(
        message, SPACE_FREQ, MARK_FREQ, SAMPLE_RATE, BAUD_RATE
    )

    # one_second_pause = np.zeros(SAMPLE_RATE * 1)

    signal = np.concatenate(
        [
            # one_second_pause,
            modulated_message,
            # one_second_pause,
        ]
    )
    #signal = signal.clip(-0.95, 0.95)
    norm_signal = np.int16(signal / np.max(np.abs(signal)) * 32767)

    # norm_signal = signal.clip(-0.5, 0.5)
    # norm_signal *= 32767 / np.max(np.abs(signal))
    # norm_signal = norm_signal.astype(np.int16)

    # Save as a WAV file
    write("rtty.wav", SAMPLE_RATE, norm_signal)


if __name__ == "__main__":
    main()
