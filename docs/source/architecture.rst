Architecture
============

GuardARC is three independent controls. Independence is the core robustness
property: the Bully Guard attributes and acts entirely on local ``ss`` data, so
it stays correct even if the Broker is down or a client never integrated.

Why three layers
----------------

On 2026-06-10 a bug in ARC's ``ssh.py`` reconnect-on-retry path leaked ~500
ESTABLISHED SSH connections to a shared cluster and overwhelmed its ``sshd``,
causing a ~9.7-hour outage. Two structural lessons drive the design:

#. **No client can be trusted to manage its own connections.** The leak came from
   inside ARC's own code. Any mechanism that relies on the client behaving will
   eventually be defeated by the client misbehaving.
#. **A monitor must never depend on the thing it monitors.** The old monitor's
   own health check *SSHed the server*; when the server was overloaded that probe
   hung for ~9 hours and the monitor went blind. GuardARC derives everything from
   **local** socket state and never SSHes a monitored server.

1. Gated Broker (cooperative)
-----------------------------

Cooperating clients ask a local broker for permission before opening a
connection and back off gracefully when denied -- zero lost work. Best-effort
only: anything that does not opt in bypasses it. That gap is why layers 2 and 3
exist.

2. Bully Guard (reactive enforcement)
-------------------------------------

A local poller inspects ``ss -tnp``, attributes connections to PIDs, and on a
misbehaving PID:

#. ``SIGSTOP`` the PID -- stop growth (reversible).
#. ``ss --kill`` its **excess** sockets down to a safe floor -- relieve the
   server. (``SIGSTOP`` alone does not close already-open connections, and those
   are the actual overload.)
#. Slack-alert with PID, cmdline, count, rate.
#. ``SIGCONT`` after a cooldown so the client reconnects gracefully.

Diffuse case (no single offender): freeze the top contributors iteratively until
the total is under cap.

3. Standing nft Rate-Cap (preventive)
-------------------------------------

A permanent ``nftables`` rule limits the rate of new outbound connections to
``server:port`` (mirroring sshd ``MaxStartups``). It is independent of the
poller -- it survives the poller crashing and hard-stops a storm at the source.

Safety invariants
-----------------

* All signalling/teardown is **strictly by PID** -- never ``pkill -f <pattern>``.
* GuardARC **self-excludes its own PID** from counting and enforcement.
* GuardARC **never SSHes a monitored server**.
