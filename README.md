# Size Check

Analyze directory sizes and quickly identify the largest files and folders.

## Usage

```bash
# Analyze current directory
python3 sizecheck.py

# Analyze specific directory
python3 sizecheck.py /path/to/directory

# Show top 20 items
python3 sizecheck.py -n 20

# Include individual files
python3 sizecheck.py --files

# Analyze with all options
python3 sizecheck.py ~/Downloads -n 15 --files
```

## Example Output

```bash
$ python3 sizecheck.py ~/Projects

Analyzing: /Users/user/Projects

Total size: 4.2 GB

Top 10 items:

Size         Type   Name
------------------------------------------------------------
1.8 GB       dir    node_modules (42.9%)
892.3 MB     dir    .git (21.2%)
654.1 MB     dir    build (15.6%)
421.8 MB     dir    dist (10.0%)
198.5 MB     dir    assets (4.7%)
89.2 MB      dir    docs (2.1%)
```

## Features

- Recursive directory size calculation
- Human-readable size formatting (B, KB, MB, GB, TB)
- Percentage breakdown
- Configurable result limit
- Optional file-level analysis
- Fast scanning with permission error handling

## Requirements

- Python 3.x
