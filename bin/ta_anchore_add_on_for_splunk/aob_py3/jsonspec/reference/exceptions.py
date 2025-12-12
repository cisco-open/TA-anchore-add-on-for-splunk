# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

"""
    jsonspec.reference.exceptions
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

"""


class NotFound(Exception):
    """raises when a document is not found"""
    pass


class Forbidden(object):
    """raises when a trying to replace <local> document"""
    pass
