# AI Assurance Cases

> Collection of AI Assurance cases using [gsn2x](https://github.com/jonasthewolf/gsn2x) syntax. See
> [assurance_cases.md](assurance_cases.md) for list of all assurance case diagrams

- [Local Deployment](#local-deployment)
- [gsn2x Image](#gsn2x-image)

## Quickstart

1. Build the image

```bash
docker build -t gsn-util .
```

2. Run the tool

```bash
docker run --rm gsn-util
```

```
usage: gsn-util [-h] {lint,txt2graph,txt2yaml,svg2png,set-background} ...

Util scripts for generating Goal Structured Notation graphs

positional arguments:
  {lint,txt2graph,txt2yaml,svg2png,set-background}
    lint                Lint a GSN document
    txt2graph           Convert a text based GSN document to a GSN diagram
    txt2yaml            Convert a text based GSN document to a valid gsn2x
                        yaml file
    svg2png             Convert SVG file to PNG
    set-background      Set the background color of the SVG file

options:
  -h, --help            show this help message and exit
```

## Building Locally

> [!IMPORTANT]  
> [gsn2x](https://github.com/jonasthewolf/gsn2x) must be downloaded and in the current working directory or available
> in the PATH. Download the relevant binary [here](https://github.com/jonasthewolf/gsn2x/releases).

1. Create venv

```bash
python3 -m venv venv
```

2. Activate venv

```bash
# Linux
. venv/bin/activate
```

```bash
# Windows
. venv/Scripts/activate
```

3. Install dependencies

```bash
pip install --prefer-binary -r requirements.txt
```

4. Run the program

```bash
python3 -m gsn-util -h
```

## gsn2x Image

A simpler image just containing the [gsn2x](https://github.com/jonasthewolf/gsn2x) is also available.

1. Build the image

```bash
docker build -t gsn2x -f gsn2x.dockerfile .
```

2. Run the tool

Create an `index.gsn.yaml` GSN yaml file in this directory that follows
the [gsn2x syntax](https://jonasthewolf.github.io/gsn2x/yaml_syntax.html)

```bash
docker run --rm -v "$(pwd):/gsn2x" gsn2x <your-gsn-file.yaml>
```

See https://jonasthewolf.github.io/gsn2x for advanced usage