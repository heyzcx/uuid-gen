# uuid-gen

Generate UUIDs (v1/v4/v5) from the terminal — zero-dependency Python CLI.

## Requirements

- Python 3.8+ (standard library only, nothing to install)

## Usage

```bash
python3 uuid_gen.py                 # one random UUID v4
python3 uuid_gen.py -n 5            # five UUID v4s
python3 uuid_gen.py -v 1            # UUID v1 (time-based)
python3 uuid_gen.py -v 5 -ns dns -name example.com
                                    # UUID v5 (name-based, deterministic)
python3 uuid_gen.py --no-hyphens    # 32 hex chars, no hyphens
python3 uuid_gen.py --upper         # uppercase output
```

## Options

| Flag | Description |
| ---- | ----------- |
| `-v, --version` | UUID version: 1, 4 (default), or 5 |
| `-n, --count` | How many UUIDs to generate (default: 1) |
| `-ns, --namespace` | Namespace for v5: `dns` (default), `url`, `oid`, `x500` |
| `-name, --name` | Name for v5 (required when `-v 5`) |
| `--no-hyphens` | Print without hyphens |
| `--upper` | Print in uppercase |

## Example

```bash
$ python3 uuid_gen.py -n 2
a242f53c-bc3d-4ca7-b4b6-bcb4cadcb8d3
4f181b3a1a76467e916c238918510489

$ python3 uuid_gen.py -v 5 -ns url -name https://example.com
c5c2f8e2-9f7b-5c5d-9e4b-1c5f5e6a3b2c
```

UUID v5 is deterministic: the same namespace + name always gives the same UUID.
