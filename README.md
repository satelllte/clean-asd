# clean_asd

Recursively remove all Ableton `.asd` files.

## Installation

Clone the repository and make the script available as a global command:

```sh
chmod +x clean_asd.py
sudo cp clean_asd.py /usr/local/bin/clean_asd
```

## Usage

To delete all `.asd` files recursively inside `--dir` directory, run:

```sh
clean_asd --dir=path/to/files
```

If you want to list the files before deletion, use `--dry-run` flag:

```sh
clean_asd --dir=path/to/files --dry-run
```
