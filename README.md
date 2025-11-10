myapp is a [Flask] boilerplate repository I use for
development.

For testing purposes, it features a "type to search" input field
for server-side filtering. This field handles approximately 200
values.  The implementation uses Unpoly’s [`up-autosubmit`][2]
and relies on [`str.startswith()`][3] for matching. Despite its
simplicity, it works well.

I took the data from
[tidytuesday](https://github.com/rfordatascience/tidytuesday/tree/main/data/2025/2025-09-09)
repositoty.


## Application

myapp uses application factory `create_app()`. See `__init_.py`.


## Style

myapp uses [Ruff] linter and formatter.


## Version control

myapp uses [Mercurial] and a hook that triggers on setting a
tag to run the `build_wheel.bash` script.


## Packaging

See `pyproject.toml`.

myapp uses [Hatchling] build backend.


## Tests

myapp uses [pytest].


## Deployment

myapp can be deployed as a wheel package in a virtual
environment. The virtual environment can be created with
[Ansible] scripts on the virtual machine under [Alpine
Linux]. Alternatively, a wheel package can be installed in a
Docker image using a Dockerfile.


## Automation

`activate.bash` is a short one-liner to activate virtual
environment for development.

`build_image.dash` builds a Docker image

`deploy.dash` deploys a Docker image to Google Cloud Run.


[Flask]: https://flask.palletsprojects.com/en/stable/
[2]: https://unpoly.com/up-autosubmit
[3]: https://docs.python.org/3/library/stdtypes.html#str.startswith
[Ruff]: https://docs.astral.sh/ruff/
[Mercurial]: https://www.mercurial-scm.org/
[Hatchling]: https://hatch.pypa.io/latest/
[pytest]: https://docs.pytest.org/en/stable/
[Ansible]: https://docs.ansible.com/ansible/latest/index.html
[Alpine Linux]: https://www.alpinelinux.org/
