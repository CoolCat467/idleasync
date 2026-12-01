# IDLEAsync
IDLE extension that adds asynchronous function support.

[![CI](https://github.com/CoolCat467/idleasync/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/CoolCat467/idleasync/actions/workflows/ci.yml)
<!-- BADGIE TIME -->

[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit)](https://github.com/pre-commit/pre-commit)

<!-- END BADGIE TIME -->

## What does this extension do?
This IDLE extension allows other extensions to run Trio-flavoured
asynchronous functions in the background via Trio's [guest mode](https://trio.readthedocs.io/en/stable/reference-lowlevel.html#what-is-guest-mode).

## Installation (Without root permissions)
1) Go to terminal and install with `pip install idleasync[user]`.
2) Run command `idleasync`. You should see the following
output: `Config should be good! Config should be good!`.
3) Open IDLE, go to `Options` -> `Configure IDLE` -> `Extensions`.
If everything went well, alongside `ZzDummy` there should be and
option called `idleasync`. This is where you can configure if
idleasync is enabled or not.

## Installation (Legacy, needs root permission)
1) Go to terminal and install with `pip install idleasync`.
2) Run command `idleasync`. You will likely see a message saying
`idleasync not in system registered extensions!`. Run the command
given to add lintcheck to your system's IDLE extension config file.
3) Again run command `idleasync`. This time, you should see the following
output: `Config should be good!`.
4) Open IDLE, go to `Options` -> `Configure IDLE` -> `Extensions`.
If everything went well, alongside `ZzDummy` there should be and
option called `idleasync`. This is where you can configure if
idleasync is enabled or not.

## Usage
```python
idleasync = editwin.extensions["idleasync"]

# Run an async function
idleasync.run(async_function)

# Add a task name that shouldn't be shown in the async task status list
idleasync.add_ignore_task_status_entry(task_name)

# Note that task names are acquired like so:
task_name = async_function.__name__
```
