# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

"""
    jsonspec.operations.exceptions
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
"""

from __future__ import absolute_import

__all__ = ['Error', 'NonexistentTarget']


class Error(LookupError):
    pass


class NonexistentTarget(Error):
    """Raised when trying to get a non existent target"""
    pass
