##############################################################################
#
# Copyright (c) 2025 Zope Foundation and Contributors.
#
# This software is subject to the provisions of the Zope Public License,
# Version 2.1 (ZPL).  A copy of the ZPL should accompany this distribution.
# THIS SOFTWARE IS PROVIDED "AS IS" AND ANY AND ALL EXPRESS OR IMPLIED
# WARRANTIES ARE DISCLAIMED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
# WARRANTIES OF TITLE, MERCHANTABILITY, AGAINST INFRINGEMENT, AND FITNESS
# FOR A PARTICULAR PURPOSE.
#
##############################################################################

import ast
import textwrap
import unittest

from zope.meta.setup_to_pyproject import parse_setup_function


def parse(source):
    """Parse the keyword arguments of the `setup()` call in `source`."""
    tree = ast.parse(textwrap.dedent(source))
    return parse_setup_function(tree.body[0].value)


class TestSetupToPyproject(unittest.TestCase):

    def test_setup_to_pyproject__parse_setup_function__1(self):
        """It parses a keyword argument given as dictionary literal."""
        setup_kwargs = parse("""
            setup(
                extras_require={
                    'test': ['zope.testrunner', 'zope.component'],
                    'docs': ['Sphinx'],
                })
            """)
        self.assertEqual(
            {'extras_require': {
                'test': ['zope.testrunner', 'zope.component'],
                'docs': ['Sphinx']}},
            setup_kwargs)

    def test_setup_to_pyproject__parse_setup_function__2(self):
        """It parses a keyword argument given as `dict()` call."""
        setup_kwargs = parse("""
            setup(
                extras_require=dict(
                    test=['zope.testrunner', 'zope.component'],
                    docs=['Sphinx'],
                ))
            """)
        self.assertEqual(
            {'extras_require': {
                'test': ['zope.testrunner', 'zope.component'],
                'docs': ['Sphinx']}},
            setup_kwargs)

    def test_setup_to_pyproject__parse_setup_function__3(self):
        """It resolves variables used inside a `dict()` call."""
        tree = ast.parse("setup(extras_require=dict(test=TESTS_REQUIRE))")
        setup_kwargs = parse_setup_function(
            tree.body[0].value, {'TESTS_REQUIRE': ['zope.testrunner']})
        self.assertEqual(
            {'extras_require': {'test': ['zope.testrunner']}}, setup_kwargs)
