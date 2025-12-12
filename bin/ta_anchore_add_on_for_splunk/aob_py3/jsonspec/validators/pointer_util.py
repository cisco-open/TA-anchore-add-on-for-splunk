# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

"""
    jsonspec.validators.pointer_util
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

"""

from __future__ import absolute_import


def pointer_join(pre, *parts):
    resp = str(pre or '#')
    if resp == '#/':
        resp == '#'
    for part in parts:
        if not resp.endswith('/'):
            resp += '/'
        resp += str(part)
    if resp == '#':
        resp = '#/'
    return resp
