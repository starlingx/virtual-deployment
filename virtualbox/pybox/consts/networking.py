# pylint: disable=too-few-public-methods

#!/usr/bin/python3
#
# SPDX-License-Identifier: Apache-2.0
#

"""
This module defines several classes and dictionaries that contain information related
to virtual machines in a lab environment.

Classes:
- `Subnets`: A class containing dictionaries for IPv4 and IPv6 subnets.
- `NICs`: A class containing dictionaries for NIC configurations of different types of
nodes in the virtual environment, such as `CONTROLLER`, `COMPUTE`, and `STORAGE`.
- `OAM`: A class containing an IP address and netmask for the out-of-band management (OAM) network.
- `Serial`: A class containing configurations for the serial ports.

"""

from sys import platform


class Subnets:
    """The `Subnets` class contains dictionaries for IPv4 and IPv6 subnets for the
    management, infrastructure, and OAM networks."""

    IPV4 = {
        "mgmt_subnet": "192.168.204.0/24",
        "infra_subnet": "192.168.205.0/24",
        "oam_subnet": "10.10.10.0/24",
    }

    IPV6 = {
        "mgmt_subnet": "aefd::/64",
        "infra_subnet": "aced::/64",
        "oam_subnet": "abcd::/64",
    }


class NICs:
    """The `NICs` class contains dictionaries for NIC configurations of different types
    of nodes in the virtual environment, such as `CONTROLLER`, `COMPUTE`, and `STORAGE`."""

    if platform in ("win32", "win64"):
        CONTROLLER = {
            "node_type": "controller",
            "1": {
                "nic": "hostonly",
                "intnet": "",
                "nictype": "82540EM",
                "nicpromisc": "deny",
                "hostonlyadapter": "VirtualBox Host-Only Ethernet Adapter",
            },
            "2": {
                "nic": "intnet",
                "intnet": "intnet-management",
                "nictype": "82540EM",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
            "3": {
                "nic": "intnet",
                "intnet": "intnet-data1",
                "nictype": "virtio",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
            "4": {
                "nic": "intnet",
                "intnet": "intnet-data2",
                "nictype": "virtio",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
        }
    else:
        CONTROLLER = {
            "node_type": "controller",
            "1": {
                "nic": "hostonly",
                "intnet": "",
                "nictype": "82540EM",
                "nicpromisc": "deny",
                "hostonlyadapter": "vboxnet0",
            },
            "2": {
                "nic": "intnet",
                "intnet": "intnet-management",
                "nictype": "82540EM",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
            "3": {
                "nic": "intnet",
                "intnet": "intnet-data1",
                "nictype": "virtio",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
            "4": {
                "nic": "intnet",
                "intnet": "intnet-data2",
                "nictype": "virtio",
                "nicpromisc": "allow-all",
                "hostonlyadapter": "none",
            },
        }

    COMPUTE = {
        "node_type": "compute",
        "1": {
            "nic": "intnet",
            "intnet": "intnet-unused1",
            "nictype": "82540EM",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
        "2": {
            "nic": "intnet",
            "intnet": "intnet-management",
            "nictype": "82540EM",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
        "3": {
            "nic": "intnet",
            "intnet": "intnet-data1",
            "nictype": "virtio",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
        "4": {
            "nic": "intnet",
            "intnet": "intnet-data2",
            "nictype": "virtio",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
    }

    STORAGE = {
        "node_type": "storage",
        "1": {
            "nic": "intnet",
            "intnet": "intnet-unused",
            "nictype": "82540EM",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
        "2": {
            "nic": "intnet",
            "intnet": "intnet-management",
            "nictype": "82540EM",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
        "3": {
            "nic": "intnet",
            "intnet": "intnet-infra",
            "nictype": "82540EM",
            "nicpromisc": "allow-all",
            "hostonlyadapter": "none",
        },
    }


class OAM:
    """The `OAM` class defines the out-of-band management (OAM) network."""

    OAM = {
        "device": "enp0s3",
        "ip": "10.10.10.254",
        "netmask": "255.255.255.0",
    }


class MGMT:
    """The `MGMT` class defines the internal management (MGMT) network."""

    MGMT = {
        "device": "enp0s8",
    }


class Serial:
    """The `Serial` class contains configurations for the serial ports."""

    SERIAL = {
        "uartbase": "0x3F8",
        "uartport": "4",
        "uartmode": "tcpserver",
        # The port number of the ssh connection of controller-1 wil be added to the uartpath so 2 deployments don't have the same TCP port.
        "uartpath": 10000,
    }
