Usage
=====

.. note::
   GuardARC is in early development. Detection (``SocketInspector``) is
   implemented and tested; enforcement thresholds and the broker protocol are
   being finalized (see the project PRD). Subcommands below are the intended
   surface.

Command line
------------

.. code-block:: bash

   guardarc --version
   guardarc status        # current per-server counts + PID attribution
   guardarc run           # the always-on guard loop
   guardarc enable-nft    # install the standing nft rate-cap
   guardarc disable-nft   # remove it

Configuration
-------------

GuardARC reads a per-server config (path via ``$GUARDARC_CONFIG``). Each server
record carries its host/IP, port, and thresholds. The server list may optionally
be seeded from ARC's ``~/.arc/settings.py`` ``servers`` dict, and GuardARC also
works for non-ARC SSH via its own config.

.. code-block:: yaml

   servers:
     - name: zeus
       host: zeus.technion.ac.il
       port: 22
       soft_cap:       # warn-only threshold        (TBD)
       hard_cap:       # act threshold              (TBD)
       burst_per_min:  # leak-rate threshold        (TBD)
       safe_floor:     # ss --kill target           (TBD)
       cooldown_sec:   # before SIGCONT             (TBD)
       action: alert   # alert | freeze | freeze+teardown
