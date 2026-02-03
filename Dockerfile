# build tool
FROM rust:1.91.1-slim-trixie AS build
RUN apt update && apt install -y git
WORKDIR /tmp
ENV GSN2X_SRC=https://github.com/jonasthewolf/gsn2x.git
ARG GSN2X_VERSION=4.2.3
RUN git clone "$GSN2X_SRC" . && git checkout "v$GSN2X_VERSION"
RUN cargo build --release

# runtime
FROM python:3.12-slim AS runtime
# install prereqs
RUN apt update && apt install -y --no-install-recommends libcairo2 && rm -rf /var/lib/apt/lists/*
# setup gsn-util
WORKDIR /gsn_util
COPY requirements.txt /gsn_util
RUN pip install --no-cache-dir --prefer-binary -r requirements.txt
# setup gsn2x
ARG GSN2X_VERSION=4.2.3
ENV GSN2X_VERSION=$GSN2X_VERSION
COPY --from=build /tmp/target/release/gsn2x /usr/local/bin
# copy gsn-util code
COPY gsn-util/ gsn_util/
RUN useradd -M -s /usr/sbin/nologin gsn-util
USER gsn-util
WORKDIR /gsn
ENTRYPOINT ["python3", "/gsn_util/gsn_util"]
CMD ["-h"]