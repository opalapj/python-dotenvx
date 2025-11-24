# python-dotenvx

Important notes about `.env` file and `dotenvx` tool in context of `Python`
projects.

Main resources:

- [`docs`][1].

[1]: https://dotenvx.com/docs

## Methods of using `.env` in `Python`

Unfortunately `Python` does not have built-in support for `.env` files (e.g.
command like `node --env-file=...`).

### `pdm`

```toml
# pyproject.toml
[tool.pdm.scripts]
_.env_file = ".env"
```

```bash
$ pdm run scripts/bare.py
```

More:

- https://pdm-project.org/en/latest/usage/scripts/#shared-options

### `PyCharm`

Add path to `.env` file in run configuration.

### `python-dotenv`

Activate venv before running.

#### Using API

```bash
$ py scripts/using_helper.py
```

> Look for a `.env` file in the same directory as the `Python` script (or
> higher up the directory tree).

#### Using CLI

```bash
$ dotenv run -- py scripts\bare.py
```

> Look for a `.env` file in current working directory.

More:

- https://pypi.org/project/python-dotenv/

### `dotenvx`

```bash
$ dotenvx run -- py scripts/bare.py
```

More:

- https://dotenvx.com/docs/quickstart/run
