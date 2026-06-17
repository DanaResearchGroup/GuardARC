Installation
============

GuardARC targets Linux workstations and requires Python 3.10+ and the system
``ss`` (iproute2) and ``nft`` (nftables) tools. Enforcement actions (signals,
socket teardown, the nft rate-cap) require root; GuardARC assumes the operator
has ``sudo`` on their own machine.

From source
-----------

.. code-block:: bash

   git clone https://github.com/DanaResearchGroup/GuardARC.git
   cd GuardARC
   pip install -e ".[dev]"      # dev extras for tests + ruff

Running always-on
------------------

A ``systemd --user`` unit template ships in ``deploy/guardarc.service``; install
it so the guard survives terminal/session close:

.. code-block:: bash

   cp deploy/guardarc.service ~/.config/systemd/user/
   systemctl --user daemon-reload
   systemctl --user enable --now guardarc

See :doc:`usage` for configuration.
