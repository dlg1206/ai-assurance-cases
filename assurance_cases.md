# AI Assurance Cases

Collection of AI-based assurance cases generated using [gsn2x](https://github.com/jonasthewolf/gsn)

## Ethical

<img src="ethical/svg/index.gsn.svg" alt="ethical gsn assurance cases">

```bash
docker run --rm -v "$(pwd)/ethical:/gsn2x" gsn-util txt2graph ethical.gsn.txt --gsn2x-out-dir svg -w 20 -c
```