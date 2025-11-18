# AI Assurance Cases

> Collection of AI Assurance cases using [gsn2x](https://github.com/jonasthewolf/gsn2x) syntax

## Quickstart

1. Build the image

```bash
docker build -t gsn2x .
```

2. Run the tool

Create an `index.gsn.yaml` GSN yaml file in this directory that follows
the [gsn2x syntax](https://jonasthewolf.github.io/gsn2x/yaml_syntax.html)

```bash
docker run --rm -v "$(pwd):/gsn2x" gsn2x <your-gsn-file.yaml>
```

See https://jonasthewolf.github.io/gsn2x for advanced usage

## Assurance Cases

### Ethical

<img src="ethical/svg/index.gsn.svg" alt="ethical gsn assurance cases">

```bash
docker run --rm -v "$(pwd)/ethical:/gsn2x" gsn2x --wrap=20 --output-dir=svg
```