# -*- coding: utf-8 -*-
'''同程艺龙 度假业务路由配置渲染与校验。'''
import ipaddress
import os
import sys

import yaml

TENANT = "同程艺龙"
CONFIG_UNIT = "tc-vacation-gw"
CONF = os.path.join(os.path.dirname(__file__), "..", "conf", "tc_vacation_routes.yaml")

DOC_RANGES = (
    ipaddress.ip_network("203.0.113.0/24"),
    ipaddress.ip_network("198.51.100.0/24"),
    ipaddress.ip_network("192.0.2.0/24"),
)


def load(path=None):
    with open(path or CONF, encoding="utf-8") as f:
        return yaml.safe_load(f)


def check(conf):
    problems = []
    if conf.get("tenant") != TENANT:
        problems.append("tenant mismatch: %r" % conf.get("tenant"))
    if conf.get("configUnit") != CONFIG_UNIT:
        problems.append("configUnit mismatch")
    seen = set()
    for route in conf.get("routes", []):
        if route["path"] in seen:
            problems.append("duplicate route %s" % route["path"])
        seen.add(route["path"])
        if route["timeout_ms"] < 300:
            problems.append("route %s timeout too small" % route["path"])
    for cidr in conf.get("network", {}).get("cidr", []):
        net = ipaddress.ip_network(cidr)
        if not any(net.subnet_of(d) for d in DOC_RANGES):
            problems.append("cidr %s outside documented ranges" % cidr)
    return problems


def main(argv):
    conf = load()
    problems = check(conf) if "--check" in argv else []
    print("%s %s routes=%d problems=%d" % (
        TENANT, CONFIG_UNIT, len(conf.get("routes", [])), len(problems)))
    for p in problems:
        print("  ! %s" % p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
