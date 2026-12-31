import unittest

from javadoc_etl import extract


SUMMARY = """
<head><title>Reader (Example API)</title></head>
<div id="method-summary-table">
  <div class="col-first">int</div>
  <div class="col-second"><a href="#read()">read</a>()</div>
  <div class="col-last">Reads one byte.</div>
  <div class="col-first">int</div>
  <div class="col-second"><a href="#read(byte%5B%5D)">read</a>(byte[] buffer)</div>
  <div class="col-last">Reads into a buffer.</div>
</div>
"""


class MethodExceptionsTest(unittest.TestCase):
    def test_only_adds_exceptions_for_the_matching_overload(self):
        cards = extract(SUMMARY + """
        <section class="detail" id="read()">
          <dl class="notes"><dt>Returns:</dt><dd>The byte read.</dd></dl>
        </section>
        <section class="detail" id="read(byte[])">
          <dl class="notes">
            <dt>Throws:</dt>
            <dd><code><a href="IOException.html">IOException</a></code> - if closed</dd>
            <dd><code>NullPointerException</code> - if the buffer
                is null</dd>
            <dt>Since:</dt><dd>2.0</dd>
          </dl>
        </section>
        """)
        self.assertEqual(cards[0][1], "Reader::Reads one byte.")
        self.assertEqual(cards[1], [
            "Reader::int read(byte[] buffer)",
            "Reader::Reads into a buffer. Throws: IOException - if closed, "
            "NullPointerException - if the buffer is null",
            "Reader",
        ])

    def test_missing_details_leave_the_summary_unchanged(self):
        self.assertEqual(extract(SUMMARY)[1][1], "Reader::Reads into a buffer.")
