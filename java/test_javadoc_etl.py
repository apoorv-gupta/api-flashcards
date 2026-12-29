import unittest

from javadoc_etl import extract


def extract_methods(class_name, signatures):
    rows = ''.join(
        '<div class="col-first">static int</div>'
        f'<div class="col-second"><code>{signature}</code></div>'
        '<div class="col-last">Description</div>'
        for signature in signatures
    )
    html = (
        f'<head><title>{class_name} (Java SE)</title></head>'
        f'<div id="method-summary-table">{rows}</div>'
    )
    return [card[0] for card in extract(html)]


class ArraysTests(unittest.TestCase):
    def test_keep_int_and_reference_overloads(self):
        signatures = [
            'compare(boolean[]&nbsp;a, boolean[]&nbsp;b)',
            'compare(int[] a, int[] b)',
            'compare(T[] a, T[] b)',
            'hashCode(Object[] a)',
        ]
        self.assertEqual(extract_methods('Arrays', signatures), [
            'Arrays::static int compare(int[] a, int[] b)',
            'Arrays::static int compare(T[] a, T[] b)',
            'Arrays::static int hashCode(Object[] a)',
        ])

    def test_skip_other_primitive_arrays(self):
        signatures = [f'hashCode({kind}[] a)' for kind in
                      ('byte', 'short', 'long', 'char', 'float', 'double')]
        self.assertEqual(extract_methods('Arrays', signatures), [])

    def test_other_classes_are_unchanged(self):
        self.assertEqual(extract_methods('Buffer', ['read(byte[] data)']),
                         ['Buffer::static int read(byte[] data)'])
