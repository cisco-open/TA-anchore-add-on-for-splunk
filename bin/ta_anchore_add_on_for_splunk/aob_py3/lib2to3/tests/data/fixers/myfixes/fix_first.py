# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

from lib2to3.fixer_base import BaseFix

class FixFirst(BaseFix):
    run_order = 1

    def match(self, node): return False
