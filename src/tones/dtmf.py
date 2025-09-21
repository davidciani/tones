import numpy as np
import scipy.io.wavfile as wavfile


def generate_dtmf_tone(digit, sample_rate=8000, duration=0.1):
    """Generates a DTMF tone for a given digit."""
    dtmf_frequencies = {
        "1": (697, 1209),
        "2": (697, 1336),
        "3": (697, 1477),
        "4": (770, 1209),
        "5": (770, 1336),
        "6": (770, 1477),
        "7": (852, 1209),
        "8": (852, 1336),
        "9": (852, 1477),
        "*": (941, 1209),
        "0": (941, 1336),
        "#": (941, 1477),
    }

    f1, f2 = dtmf_frequencies.get(digit, (0, 0))
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    tone = 0.5 * (np.sin(2 * np.pi * f1 * t) + np.sin(2 * np.pi * f2 * t))
    return tone


def generate_dtmf_sequence(
    digits, sample_rate=8000, duration=0.1, silence_duration=0.05
):
    """Generates a sequence of DTMF tones for a string of digits."""
    full_tone = np.array([])
    for digit in digits:
        tone = generate_dtmf_tone(digit, sample_rate, duration)
        full_tone = np.concatenate(
            [full_tone, tone, np.zeros(int(sample_rate * silence_duration))]
        )
    return full_tone


if __name__ == "__main__":
    phone_number = "8587365174"
    dtmf_signal = generate_dtmf_sequence(phone_number, duration=0.1)

    audio = np.int16(dtmf_signal / np.max(np.abs(dtmf_signal)) * 32767)
    print(audio.shape)

    wavfile.write("/Users/david/code/tones/dtmf_sequence.wav", 8000, audio)
