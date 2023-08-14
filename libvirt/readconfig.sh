#!/usr/bin/env bash
#
# SPDX-License-Identifier: Apache-2.0
#
# Copyright (c) 2023 Wind River Systems, Inc.
#

source set_defaults.sh

GET_CFG="./config.py $1"

export CONFIG_FILE="$1"
export BRIDGE_INTERFACE="$( ${GET_CFG} bridge_interface )"
export EXTERNAL_NETWORK="$( ${GET_CFG} ext_network )"
export EXTERNAL_IP="$( ${GET_CFG} ext_IP )"
export CONTROLLER="$( ${GET_CFG} controller )"
export WORKER="$( ${GET_CFG} worker )"
export STORAGE="$( ${GET_CFG} storage )"
export WORKER_NODES_NUMBER="$( ${GET_CFG} worker_nodes_num )"
export STORAGE_NODES_NUMBER="$( ${GET_CFG} storage_nodes_num )"
export DOMAIN_DIRECTORY="$( ${GET_CFG} domain_dir )"
export DEFAULT_DISK_DIR="$( ${GET_CFG} default_disk )"
export DEFAULT_CPU="$( ${GET_CFG} default_cpu )"
export DEFAULT_MEM="$( ${GET_CFG} default_mem )"
export AIO_DEFAULT_CPU="$( ${GET_CFG} aio_default_cpu )"
export AIO_DEFAULT_MEM="$( ${GET_CFG} aio_default_mem )"

