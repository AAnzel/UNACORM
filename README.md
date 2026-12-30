![Alt text](Data/cache_data/images/Logo.svg)

# UNACORM --- The Unified DNA Codecs Platform

[![Docker Image CI](https://github.com/AAnzel/UNACORM/actions/workflows/build_docker.yml/badge.svg)](https://github.com/AAnzel/UNACORM/actions/workflows/build_docker.yml)

## Manuscript

This tool was created for the following paper:

***"The Unified Evaluation App for DNA Data Storage Codecs"*** by Aleksandar Anžel^, Chisom Anyabolu^, Leon Wimbes, Luca Staus, Ihsan Tri Heldian, David Sonnabend, Khawla Elhadri, Samuel Becker, Felix Klein, Raffael Schön, Marius Welzel, Michael Schwarz, Bernd Freisleben, Dominik Heider, and Georges Hattab

^ --- These authors contributed equally to this work

Please cite the paper as:
```bibtex
@misc{anžel2026unifiedevaluationappdna,
      title={The Unified Evaluation App for DNA Data Storage Codecs}, 
      author={Aleksandar Anžel and Chisom Anyabolu and Leon Wimbes and Luca Staus and Ihsan Tri Heldian and David Sonnabend and Khawla Elhadri and Samuel Becker and Felix Klein and Raffael Schoen and Michael Schwarz and Marius Welzel and Bernd Freisleben and Dominik Heider and Georges Hattab},
      year={2026},
      eprint={2608.09673},
      archivePrefix={arXiv},
      primaryClass={cs.ET},
      url={https://arxiv.org/abs/2608.09673}, 
}
```

[![DOI](./Data/cache_data/images/DOI.svg)](https://doi.org/10.48550/arXiv.2608.09673)

---
Abstract:

> **Background**: Deoxyribonucleic acid (DNA) data storage is a paradigm with great potential for ultra-dense and durable information preservation. However, the rapid proliferation of coding schemes, or codecs, each with their own design constraints and reporting practices, has led to a fragmented landscape that lacks a standardized comparative assessment.  
**Methods**: We developed an open-source, modular benchmarking platform that systematically integrates and evaluates state-of-the-art DNA storage encoding and decoding methods (codecs). Our approach uses a curated, diverse set of baseline data and applies multidimensional assessment criteria that are aligned with the consensus standard of the DNA Data Storage Alliance. These criteria include encoding/decoding throughput, computational efficiency, error correction performance across substitutions, insertions, and deletions, and cost efficiency.  
**Results**: The developed platform integrates standardized wrapper functions for encoding and decoding, allows for the integration of new methods, and automates reproducible evaluations with comprehensive visual and tabular reporting. Benchmarking both contemporary and classical codecs using their default parameters and multiple metrics demonstrates that no single algorithm is optimal across all evaluated dimensions. The trade-offs between information density, success rate, runtime, and cost are quantified and shown to be critical factors in the design of future-proof formats.  
**Conclusions**: Our work establishes a rigorously standardized, open-source evaluation framework that enables reproducible benchmarking, supports evidence-based codec selection, and provides the necessary foundation for translating DNA data storage from experimental research into deployable archival systems.  


## Dependencies

The code is written in Python 3.12.2 and tested on Linux with the libraries included in the following Anaconda environment: [environment.yml](environment.yml). Some DNA coding schemes (codecs) have additional dependencies that are all included in this environment and there is no need to install them separately.

## Data

| Location | Description |
|---|---|
| [Data/](Data/) | contains all data used to evaluate codecs and store intermediary data representations |
| [Data/Original/](Data/Original/) | contains the original data used to benchmark all codecs |
| [Data/Encoded/](Data/Encoded/) | the directory is empty and used only during benchmarking coding schemes to save the encoded original data |
| [Data/Decoded/](Data/Decoded/) | the directory is empty and used only during benchmarking coding schemes to save the decoded previously encoded data |
| [Data/Uploaded/](Data/Uploaded/) | the directory is empty and used only for storing user-uploaded data |
| [Data/cache_data/](Data/cache_data/) | contains cached data |
| [Data/cache_data/benchmark_figures/](Data/cache_data/benchmark_figures/) | contains publication-ready exported figures |
| [Data/cache_data/partial_results/](Data/cache_data/partial_results/) | contains partial per-file unmerged results created during benchmarking |
| [Data/cache_data/int_detail.pkl](Data/cache_data/int_detail.pkl) | contains cached intermediary benchmark data of 5 runs for each DNA codec and each original file. This file eventually becomes [pre_detail.pkl](Data/cache_data/pre_detail.pkl) after a manual check has been performed |
| [Data/cache_data/int_summary.pkl](Data/cache_data/int_summary.pkl) | contains cached benchmark data that represents the summary of [Data/cache_data/pre_detail.pkl](Data/cache_data/pre_detail.pkl) aggregated across runs. This file eventually becomes [pre_summary.pkl](Data/cache_data/pre_summary.pkl) after a manual check has been performed |
| [Data/cache_data/pre_detail.pkl](Data/cache_data/pre_detail.pkl) | contains cached benchmark data of 5 runs for each DNA codec and each original file |
| [Data/cache_data/pre_summary.pkl](Data/cache_data/pre_summary.pkl) | contains cached benchmark data that represents the summary of [pre_detail.pkl](Data/cache_data/pre_detail.pkl) aggregated across runs |
| [Data/cache_data/huff3.dict](Data/cache_data/huff3.dict) | contains cached codebook for the 2D code |

The cached benchmark data can be re-calculated using the [Source/benchmark_ui.py](/Source/benchmark_ui.py) script and the following command:

```bash
# The user should be placed inside the Source/ directory
streamlit run benchmark_ui.py
```

If used in an HPC headless environment, the following script should be used instead [Source/benchmark_hpc.py](/Source/benchmark_hpc.py) alongside a bash wrapper [Source/hpc_slurm_benchmark.py](/Source/hpc_slurm_benchmark.py). Users should change the SLURM parameters within this script (**especially the e-mail**).


The data located in [Data/Original/](Data/Original/) was used to test and benchmark all DNA coding schemes. The directory contains the following files:

| Type | Location | Source |
|---|---|---|
| TXT | [Data/Original/Around_the_World_in_Eighty_Days.txt](Data/Original/Around_the_World_in_Eighty_Days.txt) | [https://www.gutenberg.org/ebooks/103](https://www.gutenberg.org/ebooks/103)
| TXT | [Data/Original/The_Picture_of_Dorian_Gray.txt](Data/Original/The_Picture_of_Dorian_Gray.txt) | [https://www.gutenberg.org/ebooks/174](https://www.gutenberg.org/ebooks/174)
| MP3 | [Data/Original/bbc_clock.mp3](Data/Original/bbc_clock.mp3) | [https://sound-effects.bbcrewind.co.uk/search?q=07002136](https://sound-effects.bbcrewind.co.uk/search?q=07002136)
| WAV | [Data/Original/bbc_peregrine_falcon.wav](Data/Original/bbc_peregrine_falcon.wav) | [https://sound-effects.bbcrewind.co.uk/search?q=NHU05015024](https://sound-effects.bbcrewind.co.uk/search?q=NHU05015024)
| JPG | [Data/Original/Vue_de_la_Buena_Vista.jpg](Data/Original/Vue_de_la_Buena_Vista.jpg) | [Wikimedia](https://commons.wikimedia.org/w/index.php?title=File:Les_merveilles_de_l%27industrie,_1873_%22Vue_de_la_Buena_Vista,_plantation_de_Don_Justo_Cantero,_dnas_l%27ille_de_Cuba%22_(4727225688).jpg&oldid=889592425)
| PNG | [Data/Original/all_black.png](Data/Original/all_black.png) | Created
| PDF | [Data/Original/Zero_File.pdf](Data/Original/Zero_File.pdf) | Created
| GIF | [Data/Original/nature.gif](Data/Original/nature.gif) | [https://pixabay.com/gifs/nature-autumn-landscapes-orange-3507/](https://pixabay.com/gifs/nature-autumn-landscapes-orange-3507/)
| MP4 | [Data/Original/egypt.mp4](Data/Original/egypt.mp4) | [https://pixabay.com/videos/desert-sand-egypt-culture-131220/](https://pixabay.com/videos/desert-sand-egypt-culture-131220/)



## Code
| Location | Description |
|---|---|
| [Source/](Source/) | contains all scripts necessary to run the tool |
| [Source/Encodings](Source/Encodings) | contains all DNA codecs, each in its own separate directory |
| [Source/utilities.py](Source/utilities.py) | contains the code that implements main functionalities of the platform |
| [Source/visualize.py](Source/visualize.py) | contains the code that implements visualization functionalities of the platform |
| [Source/generate_publication_figures.py](Source/generate_publication_figures.py) | contains the code that generates publication-ready figures and places them at [Data/cache_data/benchmark_figures/](Data/cache_data/benchmark_figures/) |
| [Source/text_content.py](Source/text_content.py) | contains only various markdown strings that are used to build some pages or provide help tootlips |
| [Source/mesa_call.py](Source/mesa_call.py) | contains the code that implements [MESA](https://mesa.mosla.de/) API calls using  [Source/mesa.json](Source/mesa.json) configuration |
| [Source/simulate_errors.py](Source/simulate_errors.py) | contains the code that implements DNA error simulation which replaces MESA script if necessary |
| [Source/benchmark_ui.py](Source/benchmark_ui.py) | contains the code that runs the benchmark that can be monitored via UI and creates files [Data/cache_data/pre_detail.pkl](Data/cache_data/pre_detail.pkl) and [Data/cache_data/pre_summary.pkl](Data/cache_data/pre_summary.pkl) |
| [Source/benchmark_hpc.py](Source/benchmark_hpc.py) | contains the HPC (high performance computing)-optimized code that runs the benchmark and creates files [Data/cache_data/pre_detail.pkl](Data/cache_data/pre_detail.pkl) and [Data/cache_data/pre_summary.pkl](Data/cache_data/pre_summary.pkl). This script is meant to be run headless using the runner script [Source/hpc_slurm_benchmark.sh](Source/hpc_slurm_benchmark.sh) |
| [Source/hpc_slurm_benchmark.sh](Source/hpc_slurm_benchmark.sh) | sets up the SLURM parameters and runs the [benchmark_hpc.py](Source/benchmark_hpc.py) script. Users should change the SLURM parameters within this script (**especially the e-mail**) |
| | |
| [Source/main.py](Source/main.py) | contains the code that builds the main application layout and connects all pages of the platform's dashboard |
| [Source/1_home.py](Source/1_home.py) | contains the code that builds the home page |
| [Source/2_benchmark.py](Source/2_benchmark.py) | contains the code that builds the benchmark page |
| [Source/3_upload.py](Source/3_upload.py) | contains the code that builds the upload page |
| [Source/4_about.py](Source/4_about.py) | contains the code that builds the about page |
| [Source/5_contact.py](Source/5_contact.py) | contains the code that builds the contact page |


We would like to thank the authors of the coding schemes (located at [Source/Encodings](Source/Encodings)) for helping us integrate them into our platform. We acknowledge their contributions in the table below.

| Location | Authors | Reimplemented by | Repository of the Reimplementation | Publication |
|---|---|---|---|---|
| [Simple codec](Source/Encodings/SimpleCode/) | George M. Church, Yuan Gao, and Sriram Kosuri | Khawla Elhadri | [https://github.com/ke-pm/DNA-Encoding](https://github.com/ke-pm/DNA-Encoding) | [10.1126/science.1226355](https://doi.org/10.1126/science.1226355) |
| [2D codec](Source/Encodings/The2DCode) | Robert N. Grass, Reinhard Heckel, Michela Puddu, Daniela Paunescu, and Wendelin J. Stark | Samuel Becker, Felix Klein, and Raffael Schön | [https://github.com/raeudigerRaeffi/reedSolomonDNA](https://github.com/raeudigerRaeffi/reedSolomonDNA) | [10.1002/anie.201411378](https://doi.org/10.1002/anie.201411378) |
| [XOR-based codec](Source/Encodings/XORBasedCode) | James Bornholt, Randolph Lopez, Douglas M. Carmean, Luis Ceze, Georg Seelig, and Karin Strauss | Leon Wimbes, and Luca Staus | [https://github.com/StausWimbes/XOR_based_DNA_encoding](https://github.com/StausWimbes/XOR_based_DNA_encoding) | [10.1145/2872362.2872397](https://doi.org/10.1145/2872362.2872397) |
| [Repetition codec](Source/Encodings/RepetitionCode) | Nick Goldman, Paul Bertone, Siyuan Chen, Christophe Dessimoz, Emily M. LeProust, Botond Sipos, and Ewan Birney | David Sonnabend | [https://github.com/AAnzel/UNACORM/tree/master/Source/Encodings/RepetitionCode/src](https://github.com/AAnzel/UNACORM/tree/master/Source/Encodings/RepetitionCode/src) | [10.1038/nature11875](https://doi.org/10.1038/nature11875) |
| [DNA-Aeon](Source/Encodings/DNA-Aeon) | Marius Welzel, Peter Michael Schwarz, Hannah F. Löchel, Tolganay Kabdullayeva, Sandra Clemens, Anke Becker, Bernd Freisleben, and Dominik Heider | Marius Welzel | [https://github.com/MW55/DNA-Aeon/tree/main](https://github.com/MW55/DNA-Aeon/tree/main)| [10.1038/s41467-023-36297-3](https://doi.org/10.1038/s41467-023-36297-3) |
| [NOREC4DNA Raptor-based codec](Source/Encodings/RaptorCode) | Peter Michael Schwarz & Bernd Freisleben | Peter Michael Schwarz | [https://github.com/umr-ds/NOREC4DNA/tree/dev/unified](https://github.com/umr-ds/NOREC4DNA/tree/dev/unified) | [10.1186/s12859-021-04318-x](https://doi.org/10.1186/s12859-021-04318-x) (Source codec by Amin Shokrollahi [10.1109/TIT.2006.874390](https://doi.org/10.1109/TIT.2006.874390)) |
| [NOREC4DNA LT-based codec](Source/Encodings/LTCode) | Peter Michael Schwarz & Bernd Freisleben | Peter Michael Schwarz | [https://github.com/umr-ds/NOREC4DNA/tree/dev/unified](https://github.com/umr-ds/NOREC4DNA/tree/dev/unified) | [10.1186/s12859-021-04318-x](https://doi.org/10.1186/s12859-021-04318-x) (Source codec by Michael Luby [10.1109/SFCS.2002.1181950](https://doi.org/10.1109/SFCS.2002.1181950)) |
| [NOREC4DNA Online-based codec](Source/Encodings/OnlineCode) | Peter Michael Schwarz & Bernd Freisleben | Peter Michael Schwarz | [https://github.com/umr-ds/NOREC4DNA/tree/dev/unified](https://github.com/umr-ds/NOREC4DNA/tree/dev/unified) | [10.1186/s12859-021-04318-x](https://doi.org/10.1186/s12859-021-04318-x) (Source codec by Petar Maymounkov [TR2002-833.pdf](https://cs.nyu.edu/media/publications/TR2002-833.pdf)) |
| [VNX-DNA](Source/Encodings/VNX_DNA) | Vishnu S (VSNexus Technologies) | Vishnu S | [https://github.com/vishnuselvam101-hash/VSnexustechnologies-](https://github.com/vishnuselvam101-hash/VSnexustechnologies-) | — (no publication yet) |

## Installation & Running

### Optional First Step: MESA storage simulation
If you would like to simulate DNA degradation that comes with storing DNA sequences for archival purposes, UNACORM includes MESA as the main simulator. Please note that if you have firewall or a VPN activated, MESA might not work as its container has to be able to freely connect to the UNACORM's container. If you would like to use MESA, the following sequence of instructions (for Linux-based systems) should be used to build and run the MESA container:

```bash
# How to build the docker container and run it locally

# Clone the repository
git clone -b feature/adminapikey https://github.com/umr-ds/mesa_dna_sim.git
cd mesa_dna_sim/

# Set the parameters for UNACORM connection
tmpfile=$(mktemp) && \
sed -E 's/^([[:space:]]*)#[[:space:]]*ADMIN_API_KEY:[[:space:]]*CHANGE_ME_ADMIN_API_KEY/\1ADMIN_API_KEY: UNACORM_ADMIN_API_KEY/' docker-compose.yml > "$tmpfile" && \
mv "$tmpfile" docker-compose.yml

tmpfile=$(mktemp) && \
sed -E 's|^([[:space:]]*-[[:space:]]*)/srv/docker/postgresql:/var/lib/postgresql/data$|\1./postgresql:/var/lib/postgresql/data|' docker-compose.yml > "$tmpfile" && \
mv "$tmpfile" docker-compose.yml

tmpfile=$(mktemp) && \
sed -E 's|^([[:space:]]*-[[:space:]]*)/srv/docker/redis:/data$|\1./redis-data:/data|' docker-compose.yml > "$tmpfile" && \
mv "$tmpfile" docker-compose.yml

# Compose the containers
docker compose up -d

cd ..
# From here on UNACORM installation instructions should be followed
```


### UNACORM Docker
The easiest way to install the tool is to use our latest Docker image by building a docker container and running it locally. To do so, you first need to install Docker by following the official documentation found at [https://docs.docker.com/engine/install/](https://docs.docker.com/engine/install/). After installing Docker, you should use a following sequence of instructions (for Linux-based systems) to build and run the container:

```bash
# How to build the docker container and run it locally

# Clone the repository
git clone https://github.com/AAnzel/UNACORM.git
cd UNACORM/

# Build the image
docker build -t unacorm-local:stable .

# Run the container (in detached mode)
docker run --publish 8501:8501 --detach --name unacorm-local --add-host=host.docker.internal:host-gateway unacorm-local:stable
```
You can start using the tool by opening a web browser and typing in [http://localhost:8501/](http://localhost:8501/) as the address. If you run the docker container, you have to use the IP address or hostname instead of localhost.
If you would like to remove the container and the image completely, the following sequence of commands should be used:

```bash
# ----- Stopping and removing the container -----

# Stop the running container gracefully
docker stop unacorm-local

# Remove the stopped container
docker rm unacorm-local

# ----- Removing the built image -----

# Remove the image (can refer by name or image ID)
docker rmi unacorm-local:stable

# If you want to confirm the image ID first, list images:
docker images

# Alternative forced removal (only if needed)
docker rmi -f unacorm-local:stable
```

### UNACORM Conda Environment
The platform can also be installed without the docker container. This process requires users to install Anaconda or Miniconda package managers. Users can install Conda using the instructions on the following link [https://docs.anaconda.com/miniconda/#quick-command-line-install](https://docs.anaconda.com/miniconda/#quick-command-line-install). If Conda is installed, the following sequence of instructions (for Linux-based systems) installs all dependencies and runs the dashboard:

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
streamlit run main.py
```

Every subsequent run of the tool after restarting the terminal emulator session requires activating the installed conda environment and running the dashboard. The following sequence of instructions defines that process:

```bash
conda activate unacorm_env
streamlit run main.py
```

## License

Licensed under the GNU General Public License, Version 3.0 ([LICENSE](./LICENSE) or https://www.gnu.org/licenses/gpl-3.0.en.html)


### Local Integration of Your Own Codec

To see how to locally test your codec in UNACORM, please check [LOCAL_INTEGRATION.md](LOCAL_INTEGRATION.md).

### Contribution

Any contribution intentionally submitted for inclusion in the work by you, shall be licensed under the GNU GPLv3.

**To see how to contribute, please check [CONTRIBUTE.md](CONTRIBUTE.md).**
