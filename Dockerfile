# build tool
FROM rust:1.91.1-slim-trixie AS build
RUN apt update && apt install -y git
WORKDIR /tmp
ENV GSN2X_SRC=https://github.com/jonasthewolf/gsn2x.git
ARG GSN2X_VERSION=4.2.1
RUN git clone "$GSN2X_SRC" . && git checkout "v$GSN2X_VERSION"
RUN cargo build --release

# runtime
FROM debian:trixie-slim AS runtime
ARG GSN2X_VERSION=4.2.1
ENV GSN2X_VERSION=$GSN2X_VERSION
RUN useradd -M -s /usr/sbin/nologin gsn2x
COPY --from=build /tmp/target/release/gsn2x /usr/local/bin
WORKDIR /gsn2x
USER gsn2x
ENTRYPOINT ["gsn2x"]
CMD ["-h"]

