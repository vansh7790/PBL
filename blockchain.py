# blockchain.py
import hashlib
import json
import time


def create_block(data, previous_hash="0"):
    block = {
        "timestamp": time.time(),
        "data": data,
        "previous_hash": previous_hash
    }

    block_string = json.dumps(block, sort_keys=True)
    block["hash"] = hashlib.sha256(block_string.encode()).hexdigest()

    return block
