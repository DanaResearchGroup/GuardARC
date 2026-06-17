GuardARC
========

A host-level guardrail against outgoing-SSH connection leaks.

GuardARC enforces sane limits on outgoing SSH connections from a workstation to
configured remote servers, so that a runaway client (ARC or otherwise) can never
again overwhelm a shared cluster's ``sshd``.

It is built as **three independent controls**, ordered from weakest-trust to
strongest-guarantee, so the failure of any one layer still leaves the others
enforcing:

#. **Gated Broker** -- cooperating clients ask permission before connecting and
   back off gracefully (zero lost work). Best-effort only.
#. **Bully Guard** -- a local poller attributes connections to PIDs and, on a
   misbehaving PID, ``SIGSTOP`` s it, tears down its excess sockets to relieve
   the server, alerts, then ``SIGCONT`` s after a cooldown. Trusts no client.
#. **Standing nft Rate-Cap** -- an always-on kernel rule limiting the rate of new
   outbound connections to ``server:port``. Independent of the poller.

.. toctree::
   :maxdepth: 2
   :caption: Contents

   installation
   architecture
   usage
   api

Indices
=======

* :ref:`genindex`
* :ref:`modindex`
