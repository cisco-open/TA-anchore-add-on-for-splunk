#!/bin/python

# Copyright 2025 Cisco Systems, Inc. and its affiliates
#
# SPDX-License-Identifier: Apache-2.0

# coding: utf-8

##########################################################################################################################################

# A Class to simulate dynamic inheritance of Modules and Classes
class GenericWrapper:
	def __init__(self, wrapped):
		self.wrapped = wrapped

	# Fallback lookup for undefined methods
	def __getattr__(self, name):
		return getattr(self.wrapped, name)

##########################################################################################################################################
