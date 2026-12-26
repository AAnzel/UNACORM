# Local Codec Integration and Benchmarking Guide

This guide shows how to integrate a DNA codec into the Unified DNA Codecs Platform (UNACORM) **locally**, without contributing to the main repository.

## 1. Deploy the platform locally

This process requires users to install Anaconda or Miniconda package managers. Users can install Conda using the instructions on the following link [https://docs.anaconda.com/miniconda/#quick-command-line-install](https://docs.anaconda.com/miniconda/#quick-command-line-install). Once Conda is installed, clone the repository directly (no fork is needed, git is required) and create an isolated environment:

```bash
git clone https://github.com/AAnzel/UNACORM.git
cd UNACORM/
conda env create -f environment.yml
conda activate unacorm_env
cd Source/Encodings/XORBasedCode
python setup.py install
cd ../RaptorCode
python -m build .
pip install -e .
cd ../DNA_Aeon
python setup.py
cd ../../
```

If you wish to test that everything works, run:
```bash
streamlit run main.py
```

Every subsequent run of the tool after restarting the terminal emulator session requires activating the installed conda environment and running the dashboard. The following sequence of instructions defines that process:

```bash
conda activate unacorm_env
streamlit run main.py
```

## 2. (Optional) Create a local branch

A local branch keeps your changes separate from upstream. You never push it.

```bash
git checkout -b local/my-codec
```

## 3. Add the codec files

Create a separate directory for the codec under `Source/Encodings/`:

```bash
Source/Encodings/MyCodec/
├── _init_.py
├── my_codec_wrapper.py # wrapper (step 4)
└── original/ # MyCodec's source code, or install it as a dependency
```

Install any additional dependencies into the same virtual environment.

## 4. Write the wrapper

The wrapper must expose two functions. Use OS-agnostic file handling (`os.path`, `open()`).

**Encode:** `encode(file_path, np_bool_array)`
- Input: a file path, or (preferred) a NumPy boolean array.
- Output: a list of DNA strings over the alphabet {A, C, G, T}.

**Decode:** `decode(file_path, list_of_dna_strings)`
- Input: a file path, or (preferred) a list of DNA strings.
- Output: a NumPy boolean array of the decoded DNA data.

```python
import os
import numpy as np

def encode(file_path, np_bool_array):
    if np_bool_array is None:
        with open(file_path, "rb") as f:
            raw = np.frombuffer(f.read(), dtype=np.uint8)
        np_bool_array = np.unpackbits(raw).astype(bool)

    # 1. Convert np_bool_array to the input format MyCodec expects
    # 2. Run MyCodec encoding (set redundancy, oligo length, etc.)
    # 3. Collect the resulting oligos
    dna_strings = [...]          # list of str, each over {A, C, G, T}
    return dna_strings


def decode(file_path, list_of_dna_strings):
    if list_of_dna_strings is None:
        with open(file_path, "r") as f:
            list_of_dna_strings = [l.strip() for l in f if l.strip()]

    # 1. Run MyCodec decoding on the strings
    # 2. Remove any padding so the original bit length is restored
    bits = [...]
    return np.array(bits, dtype=bool)
```

## 5. (Optional) Test the round trip

Check that decoding returns exactly the original data:

```python
import numpy as np
from Encodings.MyCodec.my_codec_wrapper import encode, decode


def test_round_trip():
    data = np.random.rand(8 * 1024) > 0.5
    dna = encode(None, data)
    assert set("".join(dna)) <= set("ACGT")
    assert np.array_equal(decode(None, dna), data)
```

Run it with:

```bash
pytest
```

## 6. Integrate the codec into UNACORM's source code

Open the [Source/utilities.py](Source/utilities.py) file and find the comment `# Importing Encodings`. Add the following import for MyCodec:

```python
from Encodings.MyCodec import my_codec_wrapper as encoding_mycodec
```

Then go to the function named `np_list_encode_decode` and after the

```python
elif str_encoding_method == "DNA_Aeon":
    np_list_generated_seq = encoding_dnaaeon.encode(path_file, "")
```

add the following:

```python
elif str_encoding_method == "MyCodec":
            np_list_generated_seq = encoding_mycodec.encode("", list_np_data)
```

and similarly for decoding, find the following:

```python
elif str_encoding_method == "DNA_Aeon":
    np_list_generated_seq = encoding_dnaaeon.decode("", list_np_data)
```

and after it add the following for MyCodec:

```python
elif str_encoding_method == "MyCodec":
            np_list_generated_seq = encoding_mycodec.decode("", list_np_data)
```

Your codec is now fully integrated into UNACORM.

## 7. Benchmark against existing codecs

After placing yourself in `Source` directory, run:
```bash
conda activate unacorm_env
streamlit run benchmark_ui.py
```

You will be presented with a page in your web browser showing the progress of benchmarking MyCode against all the files, error profiles, and other codecs. Once benchmarking is complete, the results are automatically integrated into the benchmark results. If you would like to review the results yourself before they are integrated, set `_BOOL_NO_USER_INTERACTION` to `False` in [Source/benchmark_ui.py](Source/benchmark_ui.py). This will allow you to examine your codec's results before they are added to the benchmark dataset.

## 8. (Optional) Share the codec upstream

To see how to contribute, please check [CONTRIBUTE.md](CONTRIBUTE.md).
