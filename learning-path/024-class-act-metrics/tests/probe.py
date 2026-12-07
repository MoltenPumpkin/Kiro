"""
probe.py: lets the example cases use the Metric class.

The cases file can only hold plain data (text, numbers, lists, dictionaries),
not objects. So each case gives the metric as a dictionary, and these
helpers create it and call one method.
"""

from metric import Metric


def describe(metric):
    """Create Metric(**metric) and return str() of it."""
    return str(Metric(**metric))


def ask(metric, method, value):
    """Create Metric(**metric) and return metric.method(value)."""
    return getattr(Metric(**metric), method)(value)
