"""Tests for SocketInspector parsing -- the foundation of attribution.

Attribution correctness is what everything else rests on, so the parser is
tested against the messy real-world forms of ``ss -tnp`` output: a header line,
process attribution present/absent, and multiple file descriptors per PID.
"""

from guardarc.socket_inspector import Connection, connections_to, parse_ss_output

# Captured `ss -tnp` style output (trimmed, representative).
SAMPLE = """\
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
ESTAB  0      0      10.0.0.5:54012      132.68.1.240:22   users:(("python",pid=12345,fd=7))
ESTAB  0      0      10.0.0.5:54013      132.68.1.240:22   users:(("python",pid=12345,fd=8))
SYN-SENT 0    0      10.0.0.5:54099      132.68.1.240:22   users:(("ssh",pid=999,fd=3))
ESTAB  0      0      10.0.0.5:40000      93.184.216.34:443 users:(("firefox",pid=222,fd=51))
ESTAB  0      0      10.0.0.5:40001      132.68.1.240:22
"""


def test_parses_all_connections_and_skips_header():
    conns = parse_ss_output(SAMPLE)
    assert len(conns) == 5
    assert all(isinstance(c, Connection) for c in conns)


def test_attributes_pid_and_proc():
    conns = parse_ss_output(SAMPLE)
    first = conns[0]
    assert first.pid == 12345
    assert first.proc == "python"
    assert first.fds == (7,)
    assert first.state == "ESTAB"


def test_handles_missing_process_attribution():
    conns = parse_ss_output(SAMPLE)
    bare = conns[-1]
    assert bare.pid is None
    assert bare.proc is None
    assert bare.fds == ()


def test_connections_to_filters_by_peer():
    zeus = connections_to(SAMPLE, "132.68.1.240", 22)
    # 4 of the 5 lines target zeus:22 (the firefox:443 line is excluded).
    assert len(zeus) == 4
    assert all(c.peer_addr == "132.68.1.240:22" for c in zeus)


def test_empty_and_garbage_input_is_safe():
    assert parse_ss_output("") == []
    assert parse_ss_output("not a real line\n") == []
