# AI Assurance Cases

Collection of AI-based assurance cases generated using [gsn2x](https://github.com/jonasthewolf/gsn)

## Security

<img src="security/svg/index.gsn.svg" alt="security gsn assurance cases">

```bash
docker run --rm -v "$(pwd)/security:/gsn2x" gsn-util txt2graph security.gsn.txt --gsn2x-out-dir svg -w 20 -c
```

## Safety

<img src="safety/svg/index.gsn.svg" alt="safety gsn assurance cases">

```bash
docker run --rm -v "$(pwd)/safety:/gsn2x" gsn-util txt2graph safety.gns.txt --gsn2x-out-dir svg -w 20 -c
```


## Ethical

<img src="ethical/svg/index.gsn.svg" alt="ethical gsn assurance cases">

```bash
docker run --rm -v "$(pwd)/ethical:/gsn2x" gsn-util txt2graph ethical.gsn.txt --gsn2x-out-dir svg -w 20 -c
```