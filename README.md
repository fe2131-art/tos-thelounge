# The Lounge for TOS 7 (TerraMaster App Center package)

A TOS 7 **Docker application package** for
[The Lounge](https://github.com/thelounge/thelounge)
— a modern web IRC client (always-connected, channel
scrollback) — for TerraMaster NAS devices running
TOS 7.0+.

Single container; config, users and logs stay in the
app folder, no external database. Private mode with
login required, never public: the first start creates
an admin account with a random password saved as
`.password` in the app folder. Packaged from the
official Docker Hub image, `thelounge/thelounge:4.5.2`
(amd64 + arm64).

## License

The Lounge is released under the **MIT** license;
see `upstream-LICENSE.txt`.

## First run

WARNING: it serves plain HTTP and connects out to
your IRC servers, so use it only on a trusted LAN
and never expose it to the internet. Sign in as
admin with the generated password and change it.
The first download is about 70 MB.

## Package contents

The submitted package
(`thelounge-fe2131art.tar.gz`, one per
architecture) contains `config.ini`,
`docker-compose.yml`,
`thelounge-fe2131art.lang` and
`thelounge-fe2131art.svg (PNG image content, as the portal Icon Compliance check requires)`. Run
`python3 build_packages.py` to rebuild both
architecture archives deterministically into
`dist/`; the rebuild is byte-identical to the
submitted packages.
