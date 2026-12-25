import json
import random
from pathlib import Path

import numpy

# =========================================================
# CONFIGURATION
# =========================================================

L = 19  # Address length in bases
N = 12  # Number of bytes per oligo
DATA_LENGTH = N * 8  # 96 data bases
OLIGO_LENGTH = L + DATA_LENGTH  # 115 bases

f = "CTACACGACGCTCTTCCGATCT"
r = "AGATCGGAAGAGCGGTTCAGCA"

MAX_OLIGOS = 2**L
Max_Length = MAX_OLIGOS * N * 8

METADATA_FILE = Path(__file__).resolve().parent / "dna_codec_metadata.json"

# =========================================================
# NUCLEOTIDE ENCODING
# =========================================================

t = {"0": "a", "1": "G", "a": "c", "G": "T", "c": "a", "T": "G"}

# History of the previous three nucleotides.
u1 = ""
u2 = ""
u3 = ""


def reset_encoder():
    """Reset nucleotide history."""

    global u1, u2, u3

    u1 = ""
    u2 = ""
    u3 = ""


def encode_bit(x):
    """
    Convert a binary bit into a DNA nucleotide.

    0 -> a or c
    1 -> G or T

    Randomly selects synonymous nucleotides and
    prevents homopolymer runs of four or more.
    """

    global u1, u2, u3

    u = t[x]

    if random.randint(0, 1):
        u = t[u]

    if u == u1 and u == u2 and u == u3:
        u = t[u]

    u1 = u2
    u2 = u3
    u3 = u

    return u


# =========================================================
# INTEGER / BYTE TO DNA
# =========================================================


def int2bp(param):
    """
    Convert integer to 19 DNA bases.

    Address bits are encoded LSB first.
    """

    if param < 0 or param >= MAX_OLIGOS:
        raise ValueError("Address outside supported range")

    b = format(param, "032b")

    p = ""

    for i in range(31, 32 - L - 1, -1):
        p += encode_bit(b[i])

    return p


def byt2bp(param):
    """
    Convert byte to 8 DNA bases.

    Data bits are encoded MSB first.
    """

    if param < 0 or param > 255:
        raise ValueError("Byte outside valid range")

    b = format(param, "032b")

    p = ""

    for i in range(24, 32):
        p += encode_bit(b[i])

    return p


def bits2byte(param):
    """
    Convert Boolean bits to an integer byte.

    The first Boolean is the least significant bit.
    """

    value = 0

    for i in range(len(param)):
        if param[i]:
            value |= 1 << i

    return value


# =========================================================
# METADATA MANAGEMENT
# =========================================================


def get_metadata_filename(string_file_name=None):
    """
    Always return the same metadata file location,
    independently of the input filename or working directory.
    """
    return METADATA_FILE


def save_metadata(string_file_name, metadata):
    """
    Overwrite metadata on every encoding operation.
    """
    filename = get_metadata_filename()

    with open(filename, "w") as file:
        json.dump(metadata, file, indent=4)


def load_metadata(string_file_name):
    """
    Always load metadata from the fixed metadata file.
    """

    filename = get_metadata_filename()

    if not filename.exists():
        raise FileNotFoundError("Metadata file not found: " + str(filename))

    with open(filename) as file:
        metadata = json.load(file)

    return metadata


# =========================================================
# ENCODING
# =========================================================


def encode(string_file_name, numpy_boolean_array):
    """
    Encode a Boolean array into DNA oligos.

    Parameters
    ----------
    string_file_name:
        Metadata filename prefix. Can be an empty string.

    numpy_boolean_array:
        Input Boolean array.

    Returns
    -------
    list:
        List of DNA oligo sequences.
    """

    reset_encoder()

    output_text = []

    original_length = len(numpy_boolean_array)

    if original_length > Max_Length:
        print("Input exceeds maximum encoding capacity.")
        print("Truncating input.")

        numpy_boolean_array = numpy_boolean_array[:Max_Length]

        original_length = len(numpy_boolean_array)

    output_string = f + int2bp(0)

    n = 0

    # Encode input bytes.
    for i in range(0, original_length, 8):
        chunk = numpy_boolean_array[i : i + 8]

        bytedata = bits2byte(chunk)

        output_string += byt2bp(bytedata)

        n += 1

        # Complete oligo after 12 bytes.
        if n % N == 0:
            output_string += r

            output_text.append(output_string)

            # Start next oligo.
            output_string = f + int2bp(n // N)

    # Pad final oligo with random bytes.
    # This deliberately creates one final oligo,
    # even if the input ended on an exact 12-byte boundary.

    for k in range(n % N, N):
        output_string += byt2bp(random.randint(0, 255))

    output_string += r

    output_text.append(output_string)

    # Save metadata.
    metadata = {
        "original_length": original_length,
        "number_of_oligos": len(output_text),
        "segment_size": N,
        "address_length": L,
        "oligo_length": OLIGO_LENGTH,
    }

    save_metadata(string_file_name, metadata)

    return output_text


# =========================================================
# DNA TO INTEGER / BYTE / BOOLEAN
# =========================================================


def bp2int(param):
    """
    Convert address DNA bases to integer.

    Address encoding is LSB first.
    """

    value = 0

    for i, char in enumerate(param):
        if char in ("G", "T"):
            value |= 1 << i

        elif char not in ("a", "c", "A", "C"):
            raise ValueError("Invalid nucleotide: " + char)

    return value


def bp2byt(param):
    """
    Convert 8 DNA bases into a byte.

    Data encoding is MSB first.
    """

    if len(param) != 8:
        raise ValueError("A byte must contain exactly 8 bases")

    value = 0

    for i, char in enumerate(param):
        if char in ("G", "T"):
            value |= 1 << (7 - i)

        elif char not in ("a", "c", "A", "C"):
            raise ValueError("Invalid nucleotide: " + char)

    return value


def bp2bool(byte, result_array):
    """
    Convert DNA bases into Boolean bits.

    DNA data is MSB first.
    Original Boolean data is LSB first.
    """

    for k in range(len(byte) - 1, -1, -1):
        char = byte[k]

        if char in ("G", "T"):
            result_array.append(True)

        elif char in ("a", "c", "A", "C"):
            result_array.append(False)

        else:
            raise ValueError("Invalid nucleotide: " + char)


# =========================================================
# ADDRESS EXTRACTION AND VALIDATION
# =========================================================


def get_address(oligo):
    """
    Extract the address from an oligo.
    """

    if not oligo.startswith(f):
        raise ValueError("Missing forward primer")

    if not oligo.endswith(r):
        raise ValueError("Missing reverse primer")

    data = oligo[len(f) : -len(r)]

    if len(data) != OLIGO_LENGTH:
        raise ValueError("Incorrect oligo length: " + str(len(data)))

    address = data[:L]

    return bp2int(address)


def verify_segments_order(input_list):
    """
    Sort oligos by address and verify that all addresses
    are present exactly once.

    Returns True if all addresses are consecutive.
    """

    input_list.sort(key=get_address)

    valid = True

    for i, oligo in enumerate(input_list):
        address = get_address(oligo)

        if address != i:
            print("Segment error. Expected:", i, "Found:", address)

            valid = False

    return valid


# =========================================================
# DECODING
# =========================================================


def decode(string_file_name, input_list):
    """
    Decode DNA oligos into a Boolean array.

    Missing oligos are replaced with 96 False bits.
    Duplicate oligos are ignored (first occurrence retained).
    Malformed oligos are skipped.

    The original length is retrieved from metadata.

    Returns:
        List of Boolean values.
    """

    # Load metadata
    metadata = load_metadata(string_file_name)

    original_length = metadata["original_length"]
    expected_oligos = metadata["number_of_oligos"]

    # Store valid oligos using their addresses
    valid_oligos = {}

    for oligo in input_list:
        try:
            address = get_address(oligo)

            if address >= expected_oligos:
                print("Unexpected oligo address:", address)
                continue

            if address in valid_oligos:
                print("Duplicate oligo detected:", address)
                continue

            valid_oligos[address] = oligo

        except ValueError as error:
            print("Malformed oligo:", error)
            continue

    result_array = []

    missing_addresses = []

    # Reconstruct data in the original address order
    for address in range(expected_oligos):
        if address not in valid_oligos:
            # Missing oligo: preserve its position with 96 zero bits
            print("Missing oligo:", address)

            missing_addresses.append(address)

            result_array.extend([False] * DATA_LENGTH)

            continue

        oligo = valid_oligos[address]

        data = oligo[len(f) : -len(r)]

        # Remove address
        data = data[L:]

        # Decode 12 bytes (96 bits)
        for i in range(0, DATA_LENGTH, 8):
            chunk = data[i : i + 8]

            bp2bool(chunk, result_array)

    # Remove random padding
    result_array = result_array[:original_length]

    if missing_addresses:
        print(
            "Decoding completed with",
            len(missing_addresses),
            "missing oligos:",
            missing_addresses,
        )
    else:
        print("Decoding completed successfully. No missing oligos.")

    return numpy.asarray(result_array, dtype=bool)


# =========================================================
# TESTING AND COMPARISON
# =========================================================


def testbit2byte(string_file_name):

    inarray = numpy.load(string_file_name)

    firstbyte = inarray[8:16]

    print(firstbyte)

    result = bits2byte(firstbyte)

    print(result)

    print(byt2bp(result))


def compare_input_with_output(input, output):

    input_array = numpy.load(input)

    output_array = numpy.load(output)

    print(len(input_array), len(output_array))

    equal = numpy.array_equal(input_array, output_array)

    print(input_array[16:24], output_array[16:24], equal)


# =========================================================
# ROUND-TRIP TEST
# =========================================================

if __name__ == "__main__":
    print("Starting DNA codec test...")

    # Generate test data.
    original = numpy.random.randint(0, 2, 100000).astype(bool)

    print("Original length:", len(original))

    # Encode.
    encoded = encode("", original)

    print("Number of oligos:", len(encoded))

    print("Oligo length:", len(encoded[0]))

    # Shuffle oligos to simulate sequencing reads.
    random.shuffle(encoded)

    # Decode.
    decoded = decode("", encoded)

    decoded = numpy.array(decoded, dtype=bool)

    print("Decoded length:", len(decoded))

    # Compare.
    identical = numpy.array_equal(original, decoded)

    print("Original and decoded identical:", identical)

    if identical:
        print("SUCCESS: DNA codec round-trip test passed!")
    else:
        print("ERROR: DNA codec round-trip test failed!")
