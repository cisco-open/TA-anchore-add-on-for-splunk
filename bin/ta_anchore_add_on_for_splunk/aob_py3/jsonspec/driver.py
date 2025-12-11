# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

"""
    jsonspec.driver
    ~~~~~~~~~~~~~~~

"""


try:
    from simplejson import *  # noqa
except ImportError:
    from json import *  # noqa

from functools import wraps

__all__ = ['load', 'loads', 'dump', 'dumps']

_load = load
_loads = loads


@wraps(_load)
def load(fp, *args, **kwargs):
    return _load(fp, *args, **kwargs)
load.original = _load


@wraps(_loads)
def loads(s, *args, **kwargs):
    return _loads(s, *args, **kwargs)
loads.original = _loads
