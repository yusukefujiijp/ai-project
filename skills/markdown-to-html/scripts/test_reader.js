// Run the bundled reader offline with only the DOM used by diagram rendering.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const reader = fs.readFileSync(path.join(__dirname, '../assets/reader.js'), 'utf8');
const diagram = '<svg viewBox="0 0 320 100"><path d="M0 0L10 10"/></svg>';

function figure() {
  const view = {};
  const status = { after(button) { this.button = button; } };
  const details = { open: true };
  const code = { textContent: 'graph TD\nA --> B' };
  const svg = { viewBox: { baseVal: { width: 320 } }, style: {} };
  return {
    dataset: { rendered: 'pending' }, status, details, code, svg,
    querySelector(selector) {
      if (selector === '.diagram-view svg') return view.innerHTML === diagram ? svg : null;
      return { '.diagram-view': view, '.diagram-status': status, 'pre code': code, details }[selector];
    }
  };
}

async function runReader(mermaid, count) {
  const figures = Array.from({ length: count }, figure);
  const document = {
    documentElement: { dataset: {} },
    querySelector: () => null,
    querySelectorAll: selector => selector === '.diagram' ? figures : [],
    createElement: () => ({ setAttribute() {}, addEventListener() {} })
  };
  vm.runInNewContext(reader, { document, window: { mermaid } });
  await new Promise(setImmediate); // Drain the reader's asynchronous render calls.
  assert.equal(document.documentElement.dataset.diagramsComplete, 'true');
  return figures;
}

function assertFallback(fig, reason) {
  assert.equal(fig.dataset.rendered, 'false');
  assert.equal(fig.details.open, true);
  assert.equal(fig.code.textContent, 'graph TD\nA --> B');
  assert.match(fig.status.textContent, reason);
  assert.equal(fig.status.button, undefined);
}

test('missing Mermaid leaves every definition visible', async () => {
  for (const fig of await runReader(undefined, 2)) assertFallback(fig, /Mermaid/);
});

for (const [failure, initialize] of [
  ['throws', () => { throw new Error('init'); }],
  ['rejects', () => Promise.reject(new Error('init'))]
]) {
  test('every definition stays visible when initialization ' + failure, async () => {
    const mermaid = { initialize, render: () => ({ svg: diagram }) };
    for (const fig of await runReader(mermaid, 2)) assertFallback(fig, /初期化/);
  });
}

test('the definition stays visible when render throws synchronously', async () => {
  const [fig] = await runReader({
    initialize() {},
    render() { throw new Error('render'); }
  }, 1);
  assertFallback(fig, /描画できませんでした/);
});

test('only an inserted SVG closes the definition, even after earlier failures', async () => {
  const results = [{ svg: '' }, { svg: '<p>no diagram</p>' }, null, new Error('render'), { svg: diagram }];
  const figures = await runReader({
    initialize() {},
    async render() {
      const result = results.shift();
      if (result instanceof Error) throw result;
      return result;
    }
  }, results.length);
  for (const fig of figures.slice(0, 3)) assertFallback(fig, /SVG/);
  assertFallback(figures[3], /描画できませんでした/);
  const success = figures[4];
  assert.equal(success.dataset.rendered, 'true');
  assert.equal(success.details.open, false);
  assert.equal(success.svg.style.width, '320px');
  assert.equal(success.status.button.className, 'diagram-fit');
});
