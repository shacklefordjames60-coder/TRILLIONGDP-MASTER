"""Bounded input probe for the 3I/ATLAS Figure 8 paired-beam replay.

Python 3 standard library. No full download, spectrum analysis or signal claim.
"""
import argparse
import json
import re
from urllib.request import Request, urlopen

SCAN = "fil_60861_19928_48691345_JPLH_ATLAS_0001"
FOLDER = ("https://bldata.berkeley.edu/ATLAS/ATA_ATLAS/"
          "2025-07-05-04%3A50%3A14/" + SCAN + "/LoC.C0544/")
FIGURE = "https://arxiv.org/html/2512.18142v2#S4.F8"
FREQ_MHZ = 5197.461828  # published figure label; not a new measurement
BLOCK = 4096
SIGNATURE = b"\x89HDF\r\n\x1a\n"


def probe(url, opener=urlopen):
    req = Request(url, headers={"Range": f"bytes=0-{BLOCK-1}",
                                "Accept-Encoding": "identity"})
    with opener(req, timeout=6) as reply:
        if reply.status != 206:
            raise ValueError("server did not honor the bounded byte range")
        m = re.fullmatch(r"bytes 0-4095/([1-9][0-9]*)",
                         reply.headers.get("Content-Range", ""))
        if (not m or int(m[1]) < BLOCK or
                reply.headers.get("Content-Encoding", "identity") != "identity"):
            raise ValueError("inconsistent range metadata")
        body = reply.read(BLOCK + 1)
        if len(body) != BLOCK or not any(
            body[i:i+8] == SIGNATURE for i in (0, 512, 1024, 2048)
        ):
            raise ValueError("no HDF5 signature in the bounded response")
        return {"verified_prefix_bytes": len(body), "file_bytes": int(m[1])}


def self_test():
    class Response:
        def __init__(self, status=206, header="bytes 0-4095/4000000000",
                     body=SIGNATURE.ljust(BLOCK, b"\0"), encoding="identity"):
            self.status = status
            self.headers = {"Content-Range": header, "Content-Encoding": encoding}
            self.body = body
            self.read_called = False
        def __enter__(self):
            return self
        def __exit__(self, *_):
            return False
        def read(self, n):
            assert n == BLOCK + 1
            self.read_called = True
            return self.body
    def run(r):
        def open_mock(req, timeout):
            assert req.get_header("Range") == "bytes=0-4095" and timeout == 6
            return r
        return probe("https://example.invalid/input.fbh5", open_mock)
    assert run(Response())["file_bytes"] == 4000000000
    for r, read_expected in (
        (Response(status=200), False),
        (Response(header="bytes 1-4095/4000000000"), False),
        (Response(header="bytes 0-4095/100"), False),
        (Response(encoding="gzip"), False),
        (Response(body=b"not HDF"), True),
        (Response(body=b"\0"*BLOCK), True),
        (Response(body=SIGNATURE.ljust(BLOCK+1, b"\0")), True),
    ):
        try:
            run(r)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid response accepted")
        assert r.read_called == read_expected
    print("8 bounded-probe mock tests passed; no spectrum replay")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
    else:
        results = []
        for beam in ("0000", "0001"):
            url = FOLDER + SCAN + "-beam" + beam + ".fbh5"
            try:
                results.append(dict(url=url, **probe(url)))
            except (OSError, ValueError) as exc:
                results.append(dict(url=url, status="prefix-unverified", reason=str(exc)))
        print(json.dumps({"scan": SCAN, "figure": FIGURE, "frequency_MHz": FREQ_MHZ,
                          "beams": results, "raw_spectrum_replayed": False}, indent=2))
        raise SystemExit(0 if all("file_bytes" in x for x in results) else 2)
