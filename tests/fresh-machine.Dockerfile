FROM ubuntu:26.04
RUN apt-get update && apt-get install --yes --no-install-recommends python3 git
WORKDIR /workdir
COPY . .
