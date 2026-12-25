def flatten(node, parent=""):
    """Turn nested YANG data into {'path': value} pairs."""
    items = {}
    if isinstance(node, dict):
        for key, val in node.items():
            if key.startswith("@"):
                continue
            if key == "#text":
                items[parent] = val
                continue
            path = f"{parent}/{key}" if parent else key
            items.update(flatten(val, path))
    elif isinstance(node, list):
        for i, val in enumerate(node):
            items.update(flatten(val, f"{parent}[{i}]"))
    else:
        items[parent] = node
    return items


def compare(running, baseline):
    """Return a list of settings that are missing or different."""
    issues = []
    for path, expected in baseline.items():
        if path not in running:
            issues.append({"path": path, "expected": expected,
                           "actual": None, "type": "MISSING"})
        elif str(running[path]) != str(expected):
            issues.append({"path": path, "expected": expected,
                           "actual": running[path], "type": "MISMATCH"})
    return issues
