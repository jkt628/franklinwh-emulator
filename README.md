# Emulate the [FranklinWH] API

This service runs on port 4443 with SSL to emulate the [FranklinWH] API.

A primary use is to test multi-user and multi-gateway support in the [integration] for [Home Assistant].

## Features

- Multiple users, multiple gateways, [Generator] and [Smart Circuits] modules
- Some statistics change every minute
  - but they are not designed to necessarily make sense altogether
- Force logout every 10 minutes
- Support [HTTP/2] via [hypercorn] and [FastAPI]

## Future

- the statistics should make sense
- manipulate all the controls:
  - [Generator]
  - [Smart Circuits]
  - Grid Connection
  - Operating Mode
  - Backup Reserve

## Accounts

| Account | Password | hash | Equipment |
| --- | --- | --- | --- |
| <jane@doe.com> | JaneDoe | 1e218214d6994742c9d543f8fbb5ee10 | 2 gateways with [Generator] and [Smart Circuits] |
| <john@doe.com> | JohnDoe | 9fd9f63e0d6487537569075da85a0c7f | 1 gateway |

## SSL

This service supports SSL using a server certificate with _Subject Alternative Name_ ([SAN]) for `energy.franklinwh.com`. To ease replacing the real service quietly a self-signed _Certificate Authority_ ([CA]) for `franklinwh-emulator.dev` signs the server certificate.

**Create and show the required certificates:**

```bash
make check
```

## Install

As usual for python a virtual environment is pretty much required:

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
```

## Run the service

```bash
make serve
```

## Debug the service

### CLI

```bash
make debug
```

### [VSCode]

- Open the **Run and Debug** view
- Click the down arrow and select **Add Configuration...**
- Click **Python Debugger**
- Click **Module** and enter **emulator**
- `F5` or click the _Run_ icon

## Access the service

Because this service is self-signed a certificate must be provided; which certificate and method vary by usage.

### CLI

The following methods support providing the server certificate via the environment:

```bash
export SSL_CERT_FILE=$PWD/energy.franklinwh.com.crt
```

#### curl

[curl](https://curl.se/docs/manpage.html)'s [--resolve](https://curl.se/docs/manpage.html#--resolve) parameter is straightforward:

```bash
curl -w$'\n' -v --resolve=energy.franklinwh.com:4443:[::1] https://energy.franklinwh.com:4443/openapi.json
```

#### other resolve

Other methods require resolving via /etc/hosts.

- Determine the IP address:

  ```bash
  IP=$(make show VAR=IP)
  echo $IP
  ```

- Add to /etc/hosts:

  ```bash
  sudo sed -i /energy.franklinwh.com/d /etc/hosts
  echo $IP energy.franklinwh.com | sudo tee -a /etc/hosts

#### httpx2

```bash
pip install httpx2[cli]
httpx2 -v --http2 https://energy.franklinwh.com:4443/openapi.json
```

### Redirect

Working with existing code requires a very quiet replacement. Redirect HTTPS standard port 443 to this service:

```bash
make redirect
httpx2 -v --http2 https://energy.franklinwh.com/openapi.json
```

## [Home Assistant] [integration]

This service primarily supports development of the [integration] for [Home Assistant] using the [Development Container](https://contributors.home-assistant.io/core/development/environment/#development-container) method.

- Start with [homeassistant-franklinwh-dev](https://github.com/jkt628/homeassistant-franklinwh-dev) which codifies much of the setup.
- Configure the service IP, referencing `$IP` above, into the container by adding this snippet to `core/.devcontainer/devcontainer.json`, after `"runArgs": [`

  ```text
  "--add-host=energy.franklinwh.com:$IP",
  ```

- Add the CA certificate to the container in stages.

  1. Outside the container in this directory:

     ```bash
     cp franklinwh-emulator.dev.crt $path_to/core/config/
     ```

  1. Inside the container:

     ```bash
     cat /workspaces/core/config/franklinwh-emulator.dev.crt >> "$(python -m certifi)"
     ```

  1. Start the [Home Assistant] instance with `F5`.

- Add the **FranklinWH** integration the usual way and login with one of the accounts above.  You can also login the other user by clicking **Add Hub**.

[CA]: https://en.wikipedia.org/wiki/X.509#Root_certificate
[FastAPI]: https://pypi.org/project/fastapi/
[Generator]: https://www.franklinwh.com/accessories/generator-module/
[FranklinWH]: https://franklinwh.com
[Home Assistant]: https://www.home-assistant.io/
[integration]: https://github.com/jkt628/homeassistant-franklinwh
[HTTP/2]: https://en.wikipedia.org/wiki/HTTP/2
[hypercorn]: https://pypi.org/project/Hypercorn/
[SAN]: https://en.wikipedia.org/wiki/X.509#Sample_X.509_certificates
[Smart Circuits]: https://www.franklinwh.com/accessories/smart-circuits/
[VSCode]: https://en.wikipedia.org/wiki/Visual_Studio_Code
