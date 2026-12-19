"""Check a local comparison record against the two files supplied by the caller."""
from hashlib import sha256

from .fringe import file_bytes, read_bytes
from .interchange import keys
from .regions import support, require, scalar
from .verify import compare


def check_claim(record, source, target):
    keys(record, "kind", "version", "source_sha256", "target_sha256",
         "scope", "shift", "epsilon", "rule")
    require(record["kind"] == "FringeComparison", "wrong comparison kind")
    support(type(record["version"]) is int and record["version"] == 1
            and record["scope"] == "global" and record["shift"] == "diagonal"
            and record["rule"] == "matched_regions", "unsupported comparison")
    require(isinstance(record["epsilon"], str), "expected an exact shift string")
    epsilon = scalar(record["epsilon"])
    require(epsilon >= 0, "negative shift")
    docs = []
    for key, path in [("source_sha256", source), ("target_sha256", target)]:
        data = file_bytes(path)
        require(sha256(data).hexdigest() == record[key], f"{key} mismatch")
        docs.append(read_bytes(data))
    return compare(*docs, epsilon)
