#!/usr/bin/env bash
#
# SPDX-License-Identifier: Apache-2.0
#
# Copyright (C) 2019 Intel Corporation
#
# Copyright (c) 2023 Wind River Systems, Inc.
#

source set_defaults.sh

SCRIPT_DIR="$(dirname "$(readlink -f "${BASH_SOURCE[0]}" )" )"

source ${SCRIPT_DIR}/functions.sh

while getopts "c:" o; do
    case "${o}" in
        c)
            CONFIGURATION=${OPTARG}
            ;;
        *)
            usage_destroy
            exit 1
            ;;
    esac
done
shift $((OPTIND-1))

if [[ -z ${CONFIGURATION} ]]; then
    usage_destroy
    exit -1
fi

configuration_check ${CONFIGURATION}
destroy_controller ${CONFIGURATION} ${CONTROLLER}

WORK_CFGS="duplex controllerstorage dedicatedstorage"
if [[ " $WORK_CFGS " == *" $CONFIGURATION "* ]]; then
    for ((i=0; i<=$WORKER_NODES_NUMBER; i++)); do
        destroy_node "worker" ${i} ${CONFIGURATION}
    done
fi

if ([ "$CONFIGURATION" == "dedicatedstorage" ]); then
    for ((i=0; i<=$STORAGE_NODES_NUMBER; i++)); do
        destroy_node "storage" ${i} ${CONFIGURATION}
    done
fi
