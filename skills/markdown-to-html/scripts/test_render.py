#!/usr/bin/env python3
"""Offline regression checks. Only the end-to-end cases require Pandoc."""
import base64
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

if __package__:
    from . import render
else:
    import render


SCRIPT = Path(__file__).with_name('render.py')


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements, self.text = [], []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)

    def attributes(self, tag, key):
        return [attrs[key] for name, attrs in self.elements if name == tag and key in attrs]


class TransformTests(unittest.TestCase):
    def transform(self, blocks, *options, assets=None):
        ast = {'pandoc-api-version': [1, 23], 'meta': {}, 'blocks': blocks}
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'source.md'
            source.write_text('', encoding='utf-8')
            for name, data in (assets or {}).items():
                (source.parent / name).write_bytes(data)
            output = source.with_suffix('.html')
            with patch.object(sys, 'argv', [str(SCRIPT), str(source), '-o', str(output), *options]), \
                    patch.object(shutil, 'which', return_value='pandoc'), \
                    patch.object(render, 'run_pandoc', side_effect=[json.dumps(ast), '']) as pandoc, \
                    patch('builtins.print'):
                render.main()
            return (json.loads(pandoc.call_args.args[1])['blocks'],
                    json.loads(output.with_suffix('.report.json').read_text()))

    def test_local_image_payload_stays_out_of_pandoc_json(self):
        image = {'t': 'Image', 'c': [['', [], []], [], ['figure.png', '']]}
        blocks, report = self.transform([{'t': 'Para', 'c': [image]}],
                                        assets={'figure.png': b'x' * 65536})
        self.assertEqual(report['embedded_images'], 1)
        self.assertLess(len(blocks[0]['c'][0]['c'][2][0]), 128)

    def test_parsed_query_parameters_survive_url_resolution(self):
        links = ['https://example.org/search?q=one&page=2',
                 'https://example.org/?id=3&copy=1',
                 'https://example.org/?a=1&notices=2',
                 'https://example.org/?q=a%26b%3Dc&literal=%26copy%3B',
                 'https://example.org/?q=one&amp;two']
        image = 'https://example.org/picture.png?w=100&copy=1'
        relative = 'related.md?id=3&copy=1#section'
        nodes = [{'t': 'Link', 'c': [['', [], []], [], [url, '']]} for url in [*links, relative]]
        nodes.append({'t': 'Image', 'c': [['', [], []], [], [image, '']]})
        blocks, report = self.transform([{'t': 'Para', 'c': nodes}],
                                        '--source-url', 'https://example.org/docs/source.md')
        self.assertEqual([node['c'][2][0] for node in blocks[0]['c']],
                         [*links, 'https://example.org/docs/' + relative, image])
        self.assertEqual(report['network_images'], [image])
        self.assertEqual(report['warnings'], [])

    def test_unsafe_urls_are_still_disabled(self):
        nodes = [{'t': 'Link', 'c': [['', [], []], [], ['javascript:alert(1)', '']]},
                 {'t': 'Link', 'c': [['', [], []], [], ['https://example.org/?a=1\n&copy=1', '']]},
                 {'t': 'Image', 'c': [['', [], []], [], ['mailto:test@example.org', '']]}]
        blocks, report = self.transform([{'t': 'Para', 'c': nodes}])
        self.assertEqual([node['t'] for node in blocks[0]['c']], ['Span', 'Span', 'Str'])
        self.assertEqual(report['network_images'], [])
        self.assertCountEqual(report['warnings'], ['Disabled URL scheme: javascript',
                                                   'Disabled URL scheme: mailto',
                                                   'Unsafe control characters in a URL were disabled.'])

    def test_anchors_share_heading_ids_and_reconnect_forward_links(self):
        links = [{'t': 'Link', 'c': [['', [], []], [], ['#' + target, '']]}
                 for target in ('ark-root', 'mdhtml-content', 'source-mdhtml-content', '%E7%AF%80')]
        blocks, report = self.transform([
            {'t': 'Para', 'c': links},
            {'t': 'Para', 'c': [render.raw_inline('<a id="ark-root">'), render.raw_inline('</a>'),
                                render.raw_inline("<a id='節'></a>")]},
            render.raw_block('<a id="mdhtml-content"></a>\n'),
            {'t': 'Header', 'c': [2, ['source-mdhtml-content', [], []], []]},
            render.raw_block('<a id="ark-root"></a>'),
        ])
        self.assertEqual([link['c'][2][0] for link in blocks[0]['c']],
                         ['#ark-root', '#source-mdhtml-content', '#source-mdhtml-content-2', '#節'])
        self.assertEqual(blocks[1]['c'], [{'t': 'Span', 'c': [[key, [], []], []]}
                                          for key in ('ark-root', '節')])
        self.assertEqual(blocks[2], {'t': 'Div', 'c': [['source-mdhtml-content', [], []], []]})
        self.assertEqual(blocks[3]['c'][1][0], 'source-mdhtml-content-2')
        self.assertEqual(blocks[4]['c'][0][0], 'ark-root-2')
        self.assertEqual(report['heading_count'], 1)
        self.assertFalse(any('raw HTML' in warning for warning in report['warnings']))

    def test_other_raw_markup_stays_text(self):
        markup = ['<a id="x" onclick="alert(1)"></a>', '<a href="/" id="x"></a>',
                  '<a id="x" id="y"></a>', '<a id=""></a>', '<a id="x y"></a>',
                  '<a id="x">text</a>', '<a name="x"></a>', '<a id="x"/>',
                  '<a id="x"></a><script>alert(1)</script>', '<a id="x">']
        blocks, report = self.transform([
            *map(render.raw_block, markup),
            {'t': 'Para', 'c': [render.raw_inline('<a id="x">'), {'t': 'Str', 'c': 'body'},
                                render.raw_inline('</a>'), {'t': 'RawInline', 'c': ['tex', '<a id="y"></a>']}]},
        ])
        self.assertEqual([(b['t'], b['c'][1]) for b in blocks[:-1]], [('CodeBlock', m) for m in markup])
        self.assertEqual(blocks[-1]['c'], [{'t': 'Str', 'c': text}
                                           for text in ('<a id="x">', 'body', '</a>', '<a id="y"></a>')])
        self.assertTrue(any('raw HTML' in warning for warning in report['warnings']))


@unittest.skipUnless(shutil.which('pandoc'), 'Pandoc is required for conversion checks')
class RenderTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.source = self.root / 'source.md'
        self.source.write_text('# Document\n\nOriginal source.\n', encoding='utf-8')
        self.output = self.root / 'view.html'

    def tearDown(self):
        self.temporary.cleanup()

    def render(self, *options, output=None):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.source), '-o',
                               str(output or self.output), *map(str, options)],
                              capture_output=True, text=True)

    def assert_rejected_without_writes(self, options=(), output=None, extra=()):
        watched = [self.source, *extra]
        before = {p: p.read_bytes() for p in watched}
        result = self.render(*options, output=output)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        for path, content in before.items():
            self.assertEqual(path.read_bytes(), content, str(path))
        if output is None:
            self.assertFalse(self.output.exists())

    def test_report_cannot_overwrite_source(self):
        self.assert_rejected_without_writes(('--report', self.source))

    def test_report_cannot_overwrite_html(self):
        self.assert_rejected_without_writes(('--report', self.output))

    def test_default_report_cannot_overwrite_source(self):
        self.source = self.root / 'view.report.json'
        self.source.write_text('# Still Markdown content\n', encoding='utf-8')
        self.assert_rejected_without_writes()

    def test_source_cannot_be_html_output(self):
        self.assert_rejected_without_writes(output=self.source)

    def test_symlink_and_hardlink_aliases_are_rejected(self):
        for kind in ('symlink', 'hardlink'):
            alias = self.root / (kind + '.json')
            if kind == 'symlink':
                alias.symlink_to(self.source)
            else:
                os.link(self.source, alias)
            self.assert_rejected_without_writes(('--report', alias), extra=(alias,))
        alias_output = self.root / 'hardlink.html'
        os.link(self.source, alias_output)
        self.assert_rejected_without_writes(output=alias_output, extra=(alias_output,))

    def test_report_and_html_hardlink_aliases_are_rejected(self):
        self.output.write_text('Previous HTML', encoding='utf-8')
        report = self.root / 'alias.json'
        os.link(self.output, report)
        self.assert_rejected_without_writes(('--report', report), output=self.output,
                                            extra=(self.output, report))

    def test_trusted_stylesheet_cannot_be_overwritten(self):
        css = self.root / 'custom.css'
        css.write_text('body { color: black; }', encoding='utf-8')
        self.assert_rejected_without_writes(('--extra-css', css, '--report', css), extra=(css,))

    def test_embedded_image_cannot_be_overwritten(self):
        image = self.root / 'pixel.png'
        image.write_bytes(base64.b64decode(
            'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+a2aYAAAAASUVORK5CYII='))
        self.source.write_text('# Image\n\n![Pixel](pixel.png)\n', encoding='utf-8')
        self.assert_rejected_without_writes(('--report', image), extra=(image,))

    def test_embedded_images_in_alt_text_links_and_repeated_notes(self):
        (self.root / 'first.png').write_bytes(b'first')
        (self.root / 'second.gif').write_bytes(b'second')
        literal = 'mdhtml-image-' + '0' * 32 + '-0'
        self.source.write_text(f'''{literal} `{literal}`

![outer ![inner](second.gif)](first.png "title")
[![again](first.png)](https://example.org/{literal})

Notes[^a] and again[^a].

[^a]: ![note](second.gif)
''', encoding='utf-8')
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        html = self.output.read_text()
        doc = Document(html)
        first = 'data:image/png;base64,Zmlyc3Q='
        second = 'data:image/gif;base64,c2Vjb25k'
        self.assertEqual(doc.attributes('img', 'src'), [first, first, second])
        self.assertEqual(doc.attributes('img', 'alt'), ['outer inner', 'again', 'note'])
        self.assertEqual(doc.attributes('img', 'title'), ['title'])
        self.assertEqual(''.join(doc.text).count(literal), 2)
        self.assertIn('https://example.org/' + literal, doc.attributes('a', 'href'))
        self.assertNotIn('mdhtml-image-', html.replace(literal, ''))
        report = json.loads(self.output.with_suffix('.report.json').read_text())
        self.assertEqual(report['embedded_images'], 4)
        self.assertEqual(report['network_images'], [])
        self.assertEqual(report['warnings'], [])

    def test_forward_fragments_and_heading_collisions(self):
        self.source.write_text('''# Document

[First](#mdhtml-example) [Second](#source-mdhtml-example)
[Unicode](#%E6%97%A5%E6%9C%AC%E8%AA%9E)

## mdhtml-example

First destination.

## source-mdhtml-example

Second destination.

## 日本語

Third destination.
''', encoding='utf-8')
        self.assertEqual(self.render().returncode, 0)
        doc = Document(self.output.read_text())
        ids = [a['id'] for _, a in doc.elements if 'id' in a]
        self.assertEqual(len(ids), len(set(ids)))
        fragments = [h[1:] for h in doc.attributes('a', 'href') if h.startswith('#')]
        self.assertTrue(all(fragment in ids for fragment in fragments))
        self.assertIn('source-mdhtml-example', fragments)
        self.assertIn('source-mdhtml-example-2', fragments)
        self.assertIn('日本語', fragments)

    def test_readme_anchor_targets(self):
        self.source.write_text('''# Document

| Section | Link |
|---|---|
| Introduction | [Root](#ark-root) |

<a id="ark-root"></a>

## 2.2 Root

[Next](#mdhtml-next) [Heading](#source-mdhtml-next)

<a id="mdhtml-next"></a>

## source-mdhtml-next

<a id="unsafe" onclick="alert(1)"></a>
''', encoding='utf-8')
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        doc = Document(self.output.read_text())
        ids = [attrs['id'] for _, attrs in doc.elements if 'id' in attrs]
        for identifier in ('ark-root', 'source-mdhtml-next', 'source-mdhtml-next-2'):
            self.assertEqual(ids.count(identifier), 1)
            self.assertIn('#' + identifier, doc.attributes('a', 'href'))
        self.assertIn('source-mdhtml-next-2', doc.attributes('h2', 'id'))
        self.assertNotIn('unsafe', ids)
        self.assertIn('<a id="unsafe" onclick="alert(1)"></a>', ''.join(doc.text))
        self.assertNotIn('<a id="ark-root">', ''.join(doc.text))

    def test_unrendered_local_asset_cannot_be_overwritten(self):
        image = self.root / 'drawing.svg'
        image.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding='utf-8')
        self.source.write_text('# Image\n\n![Drawing](drawing.svg)\n', encoding='utf-8')
        self.assert_rejected_without_writes(('--report', image), extra=(image,))

    def test_content_notes_math_and_unicode_survive(self):
        text = '''---
title: "Reading test"
---
# Reading test

Original **evidence** and uncertainty: perhaps, 12.5%. [Source](https://example.org/evidence)

## Table

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| one | two | three | four | five | six |

First[^same], again[^same].

[^same]: Definition with **emphasis** and a [link](https://example.org/note).

## Scripts

שְׁמַ֖ע יִשְׂרָאֵ֑ל

日本語と שָׁלוֹם and English stay mixed.

$x^2 + y^2 = z^2$

```python
print("<tag>")
```

<script>window.UNTRUSTED = true;</script>

[Unsafe](javascript:alert(1))
'''
        self.source.write_text(text, encoding='utf-8')
        before = self.source.read_bytes()
        self.assertEqual(self.render().returncode, 0)
        self.assertEqual(self.source.read_bytes(), before)
        html = self.output.read_text()
        doc = Document(html)
        displayed = ''.join(doc.text)
        for fragment in ['perhaps, 12.5%', 'שְׁמַ֖ע יִשְׂרָאֵ֑ל', '日本語と שָׁלוֹם and English', 'print("<tag>")']:
            self.assertIn(fragment, displayed)
        self.assertEqual(len([1 for tag, _ in doc.elements if tag == 'td']), 6)
        self.assertIn('math', [tag for tag, _ in doc.elements])
        self.assertIn('rtl', doc.attributes('div', 'dir'))
        self.assertIn('https://example.org/evidence', doc.attributes('a', 'href'))
        self.assertFalse(any(h.startswith('javascript:') for h in doc.attributes('a', 'href')))
        self.assertNotIn('<script>window.UNTRUSTED', html)
        self.assertIn('SIL OPEN FONT LICENSE Version 1.1', html)
        report = json.loads(self.output.with_suffix('.report.json').read_text())
        self.assertEqual(report['unique_notes'], 1)
        self.assertEqual(report['note_references'], 2)
        self.assertFalse(report['browser_verified'])
        self.assertIn('#mdhtml-ref-1-1', doc.attributes('a', 'href'))
        self.assertIn('#mdhtml-ref-1-2', doc.attributes('a', 'href'))

    def test_html_link_and_image_queries(self):
        self.source.write_text('[Source](related.md?id=3&amp;copy=1&q=a%26b)\n\n'
                               '![Remote](https://example.org/picture.png?a=1&notices=2)\n',
                               encoding='utf-8')
        result = self.render('--source-url', 'https://example.org/docs/source.md')
        self.assertEqual(result.returncode, 0, result.stderr)
        doc = Document(self.output.read_text())
        self.assertIn('https://example.org/docs/related.md?id=3&copy=1&q=a%26b',
                      doc.attributes('a', 'href'))
        self.assertEqual(doc.attributes('img', 'src'), ['https://example.org/picture.png?a=1&notices=2'])

    def test_links_assets_and_unrendered_diagram_are_reported(self):
        self.source.write_text('''# Resources

[Related](related.md) ![Missing](missing.png)
![Remote](https://example.org/picture.png)

```mermaid
flowchart TD
  A --> B
```
''', encoding='utf-8')
        result = self.render('--source-url', 'https://github.com/example/project/blob/main/docs/source.md')
        self.assertEqual(result.returncode, 0, result.stderr)
        doc = Document(self.output.read_text())
        self.assertIn('https://github.com/example/project/blob/main/docs/related.md', doc.attributes('a', 'href'))
        self.assertIn('A --> B', ''.join(doc.text))
        report = json.loads(self.output.with_suffix('.report.json').read_text())
        self.assertEqual(report['network_images'], ['https://example.org/picture.png'])
        self.assertEqual(report['mermaid_count'], 1)
        self.assertTrue(any('no rendering bundle' in w for w in report['warnings']))
        self.assertTrue(any('Unresolved local image' in w for w in report['warnings']))

    def test_page_assembly_with_mermaid_bundle_and_license(self):
        bundle = self.root / 'diagram.js'
        bundle.write_text('/* diagram */', encoding='utf-8')
        license_path = self.root / 'license.txt'
        license_path.write_text('Notice <A & B>', encoding='utf-8')
        self.source.write_text('本文 📖\n\n```mermaid\nflowchart TD\n  A --> B\n```\n', encoding='utf-8')
        result = self.render('--title', '図 <A & B>', '--mermaid-js', bundle,
                             '--mermaid-license', license_path)
        self.assertEqual(result.returncode, 0, result.stderr)
        html = self.output.read_text(encoding='utf-8')
        self.assertIn('<title>図 &lt;A &amp; B&gt;</title>', html)
        self.assertIn('<article><p>本文 📖</p>', html)
        self.assertIn('</article><template id="mdhtml-mermaid-license">Notice &lt;A &amp; B&gt;'
                      '</template></main></div><script>/* diagram */</script><script>', html)
        self.assertTrue(html.endswith('</script></body></html>'))

    def test_report_in_separate_directory(self):
        report = self.root / 'diagnostics' / 'result.json'
        result = self.render('--report', report)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(report.exists())
        self.assertTrue(self.output.read_text().startswith('<!doctype html>'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
