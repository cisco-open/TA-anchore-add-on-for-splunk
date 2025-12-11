# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

def bug(issue=None):
    message = "A known bug."
    if issue is not None:
        message += " See issue #{issue}.".format(issue=issue)
    return message
