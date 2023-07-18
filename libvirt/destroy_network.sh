#!/usr/bin/env bash
#
# SPDX-License-Identifier: Apache-2.0
#
# Copyright (c) 2023 Wind River Systems, Inc.
#

source set_defaults.sh

for i in {1..4}; do
    BRIDGE_INTERFACE_NAME=${BRIDGE_INTERFACE}$i
    if [ -d "/sys/class/net/${BRIDGE_INTERFACE_NAME}" ]; then
        sudo ip link set dev ${BRIDGE_INTERFACE_NAME} down
        sudo ip link delete dev ${BRIDGE_INTERFACE_NAME}
    fi
done
